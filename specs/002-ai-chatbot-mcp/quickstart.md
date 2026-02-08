# Quickstart Guide: AI Chatbot MCP Integration

## Overview
This guide explains how to set up and use the AI Chatbot MCP Integration feature for natural language task management.

## Prerequisites
- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- Access to Neon Serverless PostgreSQL
- OpenRouter API key
- Better Auth configuration

## Setup Instructions

### Backend Setup
1. Navigate to the backend directory: `cd backend`
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set up environment variables in `.env`:
   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/todoapp
   BETTER_AUTH_SECRET=your-super-secret-jwt-key-here-make-sure-its-long-and-random
   OPENROUTER_API_KEY=your-openrouter-api-key-here
   ```
6. Run database migrations: `python -m src.database.migrate`
7. Start the backend server: `python -m src.main`

### Frontend Setup
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Start the development server: `npm run dev`
4. The application will be available at `http://localhost:3000`

## Usage Examples

### Natural Language Task Creation
- User Input: "Add a task to buy groceries"
- System Action: Calls `add_task(title='Buy groceries')`
- Confirmation: "I've added 'Buy groceries' to your task list."

### Natural Language Task Listing
- User Input: "Show me my pending tasks"
- System Action: Calls `list_tasks(status='pending')`
- Response: Lists all pending tasks with their details.

### Natural Language Task Completion
- User Input: "Mark task 3 as complete"
- System Action: Calls `complete_task(task_id=3)`
- Confirmation: "Task 3 has been marked as complete."

### Context-Aware Task Deletion
- User Input: "Delete the meeting task"
- System Action: Calls `list_tasks()` then `delete_task(task_id=X)` where X is the ID of the meeting task
- Confirmation: "The meeting task has been deleted."

## Troubleshooting

### Common Issues
- **JWT Token Issues**: Ensure the token is valid and the user_id in the token matches the requested user_id
- **Database Connection**: Verify the DATABASE_URL is correct and the database is accessible
- **OpenRouter API**: Confirm the API key is valid and has sufficient quota

### Error Messages
- **401 Unauthorized**: Check your JWT token validity
- **403 Forbidden**: Verify that the user_id in the token matches the requested user_id
- **500 Internal Server Error**: Check server logs for detailed error information