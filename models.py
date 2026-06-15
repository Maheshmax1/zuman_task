from pydantic import BaseModel
from enum import Enum


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class TaskCreate(BaseModel):
    agent_id: str
    description: str


class Task(BaseModel):
    id: int
    agent_id: str
    description: str
    status: TaskStatus


class StatusUpdate(BaseModel):
    status: TaskStatus