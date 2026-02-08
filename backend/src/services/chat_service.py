from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
import json
from ..models.chat_message import ChatMessage, SenderType
from ..models.conversation_context import ConversationContext
from ..mcp.tools import MCPTaskTools


class ChatService:
    """
    Service class to handle chat-related operations including:
    - Storing user messages
    - Retrieving conversation history
    - Managing conversation contexts
    - Interfacing with MCP tools
    """
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.mcp_tools = MCPTaskTools(db_session)
    
    def store_user_message(
        self, 
        user_id: str, 
        conversation_id: str, 
        content: str,
        tool_calls: Optional[List[dict]] = None
    ) -> ChatMessage:
        """
        Store a user message in the database
        
        Args:
            user_id: The ID of the user sending the message
            conversation_id: The conversation thread ID
            content: The message content
            tool_calls: Optional list of tool calls made during processing
            
        Returns:
            The created ChatMessage object
        """
        # Convert tool_calls to JSON string if provided
        tool_calls_json = json.dumps(tool_calls) if tool_calls else None
        
        # Create the chat message
        chat_message = ChatMessage(
            user_id=user_id,
            conversation_id=conversation_id,
            sender_type=SenderType.user,
            content=content,
            tool_calls=tool_calls_json,
            timestamp=datetime.utcnow()
        )
        
        # Add to session and commit
        self.db_session.add(chat_message)
        self.db_session.commit()
        self.db_session.refresh(chat_message)
        
        return chat_message
    
    def store_assistant_message(
        self, 
        user_id: str, 
        conversation_id: str, 
        content: str,
        tool_responses: Optional[List[dict]] = None
    ) -> ChatMessage:
        """
        Store an assistant message in the database
        
        Args:
            user_id: The ID of the user the message is for
            conversation_id: The conversation thread ID
            content: The message content
            tool_responses: Optional list of tool responses
            
        Returns:
            The created ChatMessage object
        """
        # Convert tool_responses to JSON string if provided
        tool_responses_json = json.dumps(tool_responses) if tool_responses else None
        
        # Create the chat message
        chat_message = ChatMessage(
            user_id=user_id,
            conversation_id=conversation_id,
            sender_type=SenderType.assistant,
            content=content,
            tool_responses=tool_responses_json,
            timestamp=datetime.utcnow()
        )
        
        # Add to session and commit
        self.db_session.add(chat_message)
        self.db_session.commit()
        self.db_session.refresh(chat_message)
        
        return chat_message
    
    def get_conversation_history(
        self, 
        user_id: str, 
        conversation_id: str,
        limit: Optional[int] = 50
    ) -> List[ChatMessage]:
        """
        Retrieve conversation history for a specific conversation
        
        Args:
            user_id: The ID of the user
            conversation_id: The conversation thread ID
            limit: Maximum number of messages to return (default 50)
            
        Returns:
            List of ChatMessage objects in chronological order
        """
        # Build the query
        query = select(ChatMessage).where(
            ChatMessage.user_id == user_id,
            ChatMessage.conversation_id == conversation_id
        ).order_by(ChatMessage.timestamp.asc())
        
        # Apply limit if specified
        if limit:
            query = query.limit(limit)
        
        # Execute query
        results = self.db_session.exec(query).all()
        return results
    
    def create_or_update_conversation_context(
        self, 
        user_id: str, 
        conversation_id: str
    ) -> ConversationContext:
        """
        Create a new conversation context or update an existing one
        
        Args:
            user_id: The ID of the user
            conversation_id: The conversation thread ID
            
        Returns:
            The ConversationContext object
        """
        # Try to find existing conversation context
        existing_context = self.db_session.exec(
            select(ConversationContext).where(
                ConversationContext.user_id == user_id,
                ConversationContext.id == conversation_id
            )
        ).first()
        
        if existing_context:
            # Update the existing context
            existing_context.updated_at = datetime.utcnow()
            existing_context.active = True
            self.db_session.add(existing_context)
        else:
            # Create a new conversation context
            new_context = ConversationContext(
                id=conversation_id,
                user_id=user_id,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
                active=True
            )
            self.db_session.add(new_context)
            existing_context = new_context
        
        # Commit the changes
        self.db_session.commit()
        if not existing_context.id:  # If it's a new record, refresh to get the ID
            self.db_session.refresh(existing_context)
        
        return existing_context
    
    def get_active_conversations(self, user_id: str) -> List[ConversationContext]:
        """
        Get all active conversations for a user
        
        Args:
            user_id: The ID of the user
            
        Returns:
            List of active ConversationContext objects
        """
        query = select(ConversationContext).where(
            ConversationContext.user_id == user_id,
            ConversationContext.active == True
        ).order_by(ConversationContext.updated_at.desc())
        
        results = self.db_session.exec(query).all()
        return results
    
    def close_conversation(self, user_id: str, conversation_id: str) -> bool:
        """
        Mark a conversation as inactive
        
        Args:
            user_id: The ID of the user
            conversation_id: The conversation thread ID
            
        Returns:
            True if the conversation was closed, False otherwise
        """
        context = self.db_session.exec(
            select(ConversationContext).where(
                ConversationContext.user_id == user_id,
                ConversationContext.id == conversation_id
            )
        ).first()
        
        if context:
            context.active = False
            context.updated_at = datetime.utcnow()
            self.db_session.add(context)
            self.db_session.commit()
            return True
        
        return False