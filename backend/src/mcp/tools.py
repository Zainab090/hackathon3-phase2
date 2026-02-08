from typing import Optional, List
from sqlmodel import Session, select
from ..models.task import Task
from ..services.task_service import TaskService


class MCPTaskTools:
    """
    MCP (Model Context Protocol) tools for task management operations.
    These tools ensure all operations go through a standardized, secure, and auditable pathway.
    """
    
    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.task_service = TaskService(db_session)
    
    def add_task(self, user_id: int, title: str, description: Optional[str] = None) -> dict:
        """
        Create a new task for the specified user.
        
        Args:
            user_id: The ID of the user creating the task
            title: The title of the task
            description: Optional description of the task
            
        Returns:
            Dictionary containing the created task information
        """
        try:
            # Create the task using the service
            new_task = self.task_service.create_task(user_id, title, description)
            
            return {
                "success": True,
                "task_id": new_task.id,
                "message": f"Task '{title}' has been added successfully."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to add task."
            }
    
    def list_tasks(self, user_id: int, status: Optional[str] = None) -> dict:
        """
        List tasks for the specified user, optionally filtered by status.
        
        Args:
            user_id: The ID of the user whose tasks to list
            status: Optional status filter ('all', 'pending', 'completed')
            
        Returns:
            Dictionary containing the list of tasks
        """
        try:
            # Get tasks using the service
            tasks = self.task_service.get_tasks_by_user_id(user_id, status)
            
            task_list = []
            for task in tasks:
                task_list.append({
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at.isoformat() if task.created_at else None,
                    "updated_at": task.updated_at.isoformat() if task.updated_at else None
                })
                
            return {
                "success": True,
                "count": len(task_list),
                "tasks": task_list,
                "message": f"Retrieved {len(task_list)} tasks for user {user_id}."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to list tasks."
            }
    
    def complete_task(self, user_id: int, task_id: int) -> dict:
        """
        Mark a task as complete for the specified user.
        
        Args:
            user_id: The ID of the user
            task_id: The ID of the task to complete
            
        Returns:
            Dictionary containing the result of the operation
        """
        try:
            # Get the task first to verify it belongs to the user
            task = self.task_service.get_task_by_id_and_user(task_id, user_id)
            if not task:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user",
                    "message": f"Task with ID {task_id} not found or does not belong to user {user_id}."
                }
            
            # Update the task to completed
            updated_task = self.task_service.update_task(task_id, completed=True)
            
            return {
                "success": True,
                "task_id": updated_task.id,
                "message": f"Task '{updated_task.title}' has been marked as complete."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to complete task."
            }
    
    def delete_task(self, user_id: int, task_id: int) -> dict:
        """
        Delete a task for the specified user.
        
        Args:
            user_id: The ID of the user
            task_id: The ID of the task to delete
            
        Returns:
            Dictionary containing the result of the operation
        """
        try:
            # Get the task first to verify it belongs to the user
            task = self.task_service.get_task_by_id_and_user(task_id, user_id)
            if not task:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user",
                    "message": f"Task with ID {task_id} not found or does not belong to user {user_id}."
                }
            
            # Delete the task
            self.task_service.delete_task(task_id)
            
            return {
                "success": True,
                "task_id": task_id,
                "message": f"Task '{task.title}' has been deleted."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to delete task."
            }
    
    def update_task(
        self, 
        user_id: int, 
        task_id: int, 
        title: Optional[str] = None, 
        description: Optional[str] = None
    ) -> dict:
        """
        Update a task for the specified user.
        
        Args:
            user_id: The ID of the user
            task_id: The ID of the task to update
            title: Optional new title for the task
            description: Optional new description for the task
            
        Returns:
            Dictionary containing the updated task information
        """
        try:
            # Get the task first to verify it belongs to the user
            task = self.task_service.get_task_by_id_and_user(task_id, user_id)
            if not task:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user",
                    "message": f"Task with ID {task_id} not found or does not belong to user {user_id}."
                }
            
            # Prepare update data
            update_data = {}
            if title is not None:
                update_data["title"] = title
            if description is not None:
                update_data["description"] = description
            
            # Update the task
            updated_task = self.task_service.update_task(task_id, **update_data)
            
            return {
                "success": True,
                "task_id": updated_task.id,
                "message": f"Task has been updated.",
                "updated_fields": list(update_data.keys())
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to update task."
            }