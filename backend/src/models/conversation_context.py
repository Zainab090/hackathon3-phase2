from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from backend.models.user import User


class ConversationContext(SQLModel, table=True):
    """
    Maintains metadata about a conversation thread
    """
    id: str = Field(primary_key=True)  # unique identifier for the conversation
    user_id: uuid.UUID = Field(foreign_key="user.id")  # identifies the user who owns the conversation
    created_at: datetime = Field(default_factory=datetime.utcnow)  # when the conversation started
    updated_at: datetime = Field(default_factory=datetime.utcnow)  # when the conversation was last updated
    active: bool = Field(default=True)  # whether the conversation is currently active
    
    # Relationship to User model
    user: "User" = Relationship(back_populates="conversations")