from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid
from enum import Enum

if TYPE_CHECKING:
    from backend.models.user import User


class SenderType(str, Enum):
    user = "user"
    assistant = "assistant"


class ChatMessage(SQLModel, table=True):
    """
    Represents a message in a conversation between user and AI assistant
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")  # identifies the user who sent the message
    conversation_id: str  # identifies the conversation thread
    sender_type: SenderType  # indicates who sent the message
    content: str  # the actual message content
    timestamp: datetime = Field(default_factory=datetime.utcnow)  # when the message was created
    tool_calls: Optional[str] = None  # any tool calls made as part of this message (stored as JSON string)
    tool_responses: Optional[str] = None  # responses from tools called (stored as JSON string)
    
    # Relationship to User model
    user: "User" = Relationship(back_populates="chat_messages")