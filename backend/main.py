import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables from .env file
load_dotenv()

from src.api import auth, tasks, chat
from src.database.database import engine
from src.models.user import User
from src.models.task import Task
from src.models.chat_message import ChatMessage
from src.models.conversation_context import ConversationContext


# Create the FastAPI app
app = FastAPI(title="Todo API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the API routers
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

# Create the database tables
@app.on_event("startup")
def on_startup():
    # Create database tables
    User.metadata.create_all(engine)
    Task.metadata.create_all(engine)
    ChatMessage.metadata.create_all(engine)
    ConversationContext.metadata.create_all(engine)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)