from sqlmodel import Session, select
from models.task import Task, TaskCreate, TaskUpdate
from typing import List, Optional
import uuid

def create_task(db_session: Session, task: TaskCreate, user_id: uuid.UUID) -> Task:
    db_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=user_id
    )
    db_session.add(db_task)
    db_session.commit()
    db_session.refresh(db_task)
    return db_task

def get_tasks(db_session: Session, user_id: uuid.UUID) -> List[Task]:
    """
    Get all tasks for a specific user, ensuring user isolation
    """
    tasks = db_session.exec(select(Task).where(Task.user_id == user_id)).all()
    return tasks

def get_task(db_session: Session, task_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Task]:
    """
    Get a specific task for a specific user, ensuring user isolation
    """
    task = db_session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == user_id)
    ).first()
    return task

def update_task(db_session: Session, task_id: uuid.UUID, task_update: TaskUpdate, user_id: uuid.UUID) -> Optional[Task]:
    """
    Update a specific task for a specific user, ensuring user isolation
    """
    db_task = db_session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == user_id)
    ).first()

    if not db_task:
        return None

    # Update only the fields that are provided
    for field, value in task_update.dict(exclude_unset=True).items():
        setattr(db_task, field, value)

    db_session.add(db_task)
    db_session.commit()
    db_session.refresh(db_task)
    return db_task

def delete_task(db_session: Session, task_id: uuid.UUID, user_id: uuid.UUID) -> bool:
    """
    Delete a specific task for a specific user, ensuring user isolation
    """
    task = db_session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == user_id)
    ).first()

    if not task:
        return False

    db_session.delete(task)
    db_session.commit()
    return True