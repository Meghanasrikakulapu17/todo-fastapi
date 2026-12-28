# To-Do API: FastAPI + SQLModel + SQLAlchemy + MySQL

## How a request flows
Client -> FastAPI route -> validation (TodoCreate / TodoUpdate)
-> Session (SQLModel) -> engine (SQLAlchemy) -> PyMySQL -> MySQL
-> response shaped by TodoRead -> Client

## What each tool does
- **FastAPI**: URLs, request handling, automatic docs
- **SQLModel**: one class style for both tables and validation
- **SQLAlchemy**: the engine underneath SQLModel that talks to the database
- **MySQL**: stores the data

## Files
- `database.py`: connection, session, table creation
- `models.py`: table and request/response shapes
- `main.py`: API routes

## Steps to run
1. Install Python 3.10+ and MySQL Server.
2. In the MySQL shell: `CREATE DATABASE todo_db;`
3. In this folder: `python -m venv venv`
4. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
5. `pip install -r requirements.txt`
6. Copy `env.example` to `.env` and set your password.
7. `uvicorn main:app --reload`
8. Open http://127.0.0.1:8000/docs and try the routes.

## Routes
| Method | URL | Action |
|---|---|---|
| POST | /todos | Add a task |
| GET | /todos?completed=false | List and filter tasks |
| GET | /todos/{id} | View one task |
| PATCH | /todos/{id} | Edit or mark done |
| DELETE | /todos/{id} | Remove a task |

## Test example
POST /todos

    {"title": "Learn FastAPI", "description": "Build a to-do app"}

PATCH /todos/1

    {"completed": true}

## Check the data in MySQL
    USE todo_db;
    SELECT * FROM todo;
