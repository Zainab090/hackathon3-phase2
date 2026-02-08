from fastapi import APIRouter, Depends, HTTPException, status, Path
from sqlmodel import Session
from src.database.database import get_session
from src.models.task import Task, TaskCreate, TaskRead, TaskUpdate
from src.services.task_service import create_task, get_tasks, get_task, update_task, delete_task
from src.api.auth_dependencies import verify_token
from typing import List
import uuid

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=List[TaskRead])
def read_tasks(
    db: Session = Depends(get_session),
    current_user_id: uuid.UUID = Depends(verify_token)
):
    tasks = get_tasks(db, current_user_id)
    return tasks

@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_new_task(
    task: TaskCreate,
    db: Session = Depends(get_session),
    current_user_id: uuid.UUID = Depends(verify_token)
):
    db_task = create_task(db, task, current_user_id)
    return db_task

@router.get("/{task_id}", response_model=TaskRead)
def read_task(
    task_id: uuid.UUID = Path(..., title="The ID of the task to retrieve"),
    db: Session = Depends(get_session),
    current_user_id: uuid.UUID = Depends(verify_token)
):
    db_task = get_task(db, task_id, current_user_id)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )
    return db_task

@router.put("/{task_id}", response_model=TaskRead)
def update_existing_task(
    task_id: uuid.UUID,
    task_update: TaskUpdate,
    db: Session = Depends(get_session),
    current_user_id: uuid.UUID = Depends(verify_token)
):
    updated_task = update_task(db, task_id, task_update, current_user_id)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )
    return updated_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_task(
    task_id: uuid.UUID,
    db: Session = Depends(get_session),
    current_user_id: uuid.UUID = Depends(verify_token)
):
    success = delete_task(db, task_id, current_user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )
    return