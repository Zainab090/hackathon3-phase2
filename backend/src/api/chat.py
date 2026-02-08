from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
import uuid
from ..database.database import get_engine
from ..auth.auth_handler import get_current_user
from ..services.chat_service import ChatService
from ..mcp.tools import MCPTaskTools
from ..models.chat_message import SenderType
import openai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize router
router = APIRouter()

# Initialize OpenRouter client
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is required")

client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ToolCallResult(BaseModel):
    tool_name: str
    arguments: Dict[str, Any]
    result: Dict[str, Any]


class ChatResponse(BaseModel):
    conversation_id: str
    response: str
    tool_calls: List[ToolCallResult] = []


def get_db_session():
    """Dependency to get database session"""
    engine = get_engine()
    with Session(engine) as session:
        yield session


@router.post("/{user_id}/chat", response_model=ChatResponse)
async def process_chat_message(
    user_id: str,
    chat_request: ChatRequest,
    current_user_id: str = Depends(get_current_user),
    db_session: Session = Depends(get_db_session)
):
    """
    Process a user's natural language message and return an AI response with any tool call results.
    
    Args:
        user_id: The ID of the user making the request (must match JWT)
        chat_request: The chat request containing the message and optional conversation ID
        current_user_id: The user ID from the JWT token (dependency)
        db_session: Database session (dependency)
        
    Returns:
        ChatResponse containing conversation ID, AI response, and tool call results
    """
    # Verify that the user_id in the path matches the user_id in the JWT token
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match user ID in token"
        )
    
    # Validate that user_id is a valid UUID
    try:
        uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )
    
    # Generate conversation ID if not provided
    conversation_id = chat_request.conversation_id or str(uuid.uuid4())
    
    # Initialize services
    chat_service = ChatService(db_session)
    
    # Store the user's message
    user_message = chat_service.store_user_message(
        user_id=user_id,
        conversation_id=conversation_id,
        content=chat_request.message
    )
    
    # Create or update conversation context
    chat_service.create_or_update_conversation_context(
        user_id=user_id,
        conversation_id=conversation_id
    )
    
    # Get conversation history for context
    conversation_history = chat_service.get_conversation_history(
        user_id=user_id,
        conversation_id=conversation_id,
        limit=10  # Get last 10 messages for context
    )
    
    # Build message array for the agent
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant that manages tasks for users. "
                "Interpret natural language requests and map them to appropriate MCP tools. "
                "Always confirm actions to the user with friendly, concise messages. "
                "Handle errors gracefully with helpful feedback. "
                "Only perform actions for the authenticated user."
            )
        }
    ]
    
    # Add conversation history to messages
    for msg in conversation_history:
        role = "user" if msg.sender_type == SenderType.user else "assistant"
        messages.append({
            "role": role,
            "content": msg.content
        })
    
    # Add the new user message
    messages.append({
        "role": "user",
        "content": chat_request.message
    })
    
    # Define available tools (MCP tools)
    tools = [
        {
            "type": "function",
            "function": {
                "name": "add_task",
                "description": "Create a new task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "The title of the task"},
                        "description": {"type": "string", "description": "Optional description of the task"}
                    },
                    "required": ["title"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "list_tasks",
                "description": "List tasks by status (all, pending, completed)",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
                    }
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "complete_task",
                "description": "Mark a task complete",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "integer", "description": "The ID of the task to complete"}
                    },
                    "required": ["task_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "delete_task",
                "description": "Delete a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "integer", "description": "The ID of the task to delete"}
                    },
                    "required": ["task_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "update_task",
                "description": "Update task title or description",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "integer", "description": "The ID of the task to update"},
                        "title": {"type": "string", "description": "New title for the task"},
                        "description": {"type": "string", "description": "New description for the task"}
                    },
                    "required": ["task_id"]
                }
            }
        }
    ]
    
    try:
        # Call the OpenRouter model with tools
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",  # Using a common model; can be configured differently
            messages=messages,
            tools=tools,
            tool_choice="auto",
            max_tokens=500,
        )
        
        # Process the response
        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls
        
        tool_call_results = []
        
        # Execute tool calls if any
        if tool_calls:
            mcp_tools = MCPTaskTools(db_session)
            
            for tool_call in tool_calls:
                function_name = tool_call.function.name
                function_args = eval(tool_call.function.arguments)
                
                # Add user_id to function arguments for all calls
                function_args["user_id"] = user_id
                
                # Execute the appropriate tool function
                if function_name == "add_task":
                    result = mcp_tools.add_task(**function_args)
                elif function_name == "list_tasks":
                    result = mcp_tools.list_tasks(**function_args)
                elif function_name == "complete_task":
                    result = mcp_tools.complete_task(**function_args)
                elif function_name == "delete_task":
                    result = mcp_tools.delete_task(**function_args)
                elif function_name == "update_task":
                    result = mcp_tools.update_task(**function_args)
                else:
                    result = {
                        "success": False,
                        "error": f"Unknown tool: {function_name}",
                        "message": f"Unknown tool: {function_name}"
                    }
                
                # Store the tool call result
                tool_call_results.append(
                    ToolCallResult(
                        tool_name=function_name,
                        arguments=function_args,
                        result=result
                    )
                )
        
        # Get the AI's response text
        ai_response = response_message.content or "I processed your request."
        
        # Store the assistant's response
        chat_service.store_assistant_message(
            user_id=user_id,
            conversation_id=conversation_id,
            content=ai_response,
            tool_responses=[result.dict() for result in tool_call_results]
        )
        
        # Return the response
        return ChatResponse(
            conversation_id=conversation_id,
            response=ai_response,
            tool_calls=tool_call_results
        )
        
    except Exception as e:
        # Handle any errors during AI processing
        error_message = f"Sorry, I encountered an error processing your request: {str(e)}"
        
        # Store the error response
        chat_service.store_assistant_message(
            user_id=user_id,
            conversation_id=conversation_id,
            content=error_message
        )
        
        # Return error response
        return ChatResponse(
            conversation_id=conversation_id,
            response=error_message,
            tool_calls=[]
        )