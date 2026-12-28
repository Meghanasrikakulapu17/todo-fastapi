from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Session, select

from database import create_tables, get_session
from models import Todo, TodoCreate, TodoRead, TodoUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(title="To-Do API", lifespan=lifespan)
SessionDep = Annotated[Session, Depends(get_session)]


def find_todo(todo_id: int, session: SessionDep) -> Todo:
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Task not found")
    return todo


TodoDep = Annotated[Todo, Depends(find_todo)]


def save(todo: Todo, session: Session) -> Todo:
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


@app.post("/todos", response_model=TodoRead, status_code=201)
def create_todo(data: TodoCreate, session: SessionDep):
    return save(Todo.model_validate(data), session)


@app.get("/todos", response_model=list[TodoRead])
def list_todos(
    session: SessionDep,
    completed: bool | None = None,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    query = select(Todo)
    if completed is not None:
        query = query.where(Todo.completed == completed)
    return session.exec(query.order_by(Todo.id).offset(offset).limit(limit)).all()


@app.get("/todos/{todo_id}", response_model=TodoRead)
def get_todo(todo: TodoDep):
    return todo


@app.patch("/todos/{todo_id}", response_model=TodoRead)
def update_todo(data: TodoUpdate, todo: TodoDep, session: SessionDep):
    todo.sqlmodel_update(data.model_dump(exclude_unset=True))
    return save(todo, session)


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo: TodoDep, session: SessionDep):
    session.delete(todo)
    session.commit()
