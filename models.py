from datetime import datetime

from pydantic import field_validator
from sqlalchemy import func
from sqlmodel import Field, SQLModel


class TodoBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    completed: bool = False


class Todo(TodoBase, table=True):
    """The MySQL table."""
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime | None = Field(
        default=None, sa_column_kwargs={"server_default": func.now()}
    )
    updated_at: datetime | None = Field(
        default=None,
        sa_column_kwargs={"server_default": func.now(), "onupdate": func.now()},
    )


class TodoCreate(TodoBase):
    """What the client sends to create a task."""


class TodoUpdate(SQLModel):
    """All fields optional, for partial updates."""
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    completed: bool | None = None

    @field_validator("title", "completed")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("cannot be null")
        return value


class TodoRead(TodoBase):
    """What the API returns."""
    id: int
    created_at: datetime
    updated_at: datetime
