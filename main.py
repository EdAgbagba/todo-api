from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from typing import Annotated, Any
import datetime
from enum import Enum

app = FastAPI()

todolist = []


class Statuses(str, Enum):
    notstarted = "Not started"
    inprogress = "In Progress"
    completed = "Completed"
    paused = "Paused"


class Todo(BaseModel):
    id: int
    title: str
    created_at: str
    details: str | None = None
    last_modified_at: str | None = None
    status: str


class Userinput(BaseModel):
    title: str
    details: str | None = None


# create, get all tasks, update, delete, mark complete, mark in progress, get all tasks by progress


@app.post("/todos/create", status_code=201, response_model=Todo)
async def create_new_todo_task(todo: Userinput) -> Any:
    id = (todolist[-1].id if len(todolist) > 0 else 0) + 1
    todolist.append(
        Todo(
            id=id,
            title=todo.title,
            created_at=datetime.datetime.now().strftime("%Y-%m-%m %H:%M:%S"),
            status="Not started",
        )
    )
    return todolist[-1]


@app.get("/todos/alltodos", response_model=list[Todo])
async def get_all_todo_tasks(
    title: Annotated[str | None, Query(max_length=50)] = None,
) -> Any:
    if title:
        return [todo for todo in todolist if todo.title == title]
    else:
        return todolist


@app.put("/todos/update/{id}", response_model=Todo)
async def update_todo_task(
    id: int, title: str | None = None, details: str | None = None
):
    found = False
    for todo in todolist:
        if todo.id == id:
            found = True
            if title:
                todo.title = title
                todo.last_modified_at = datetime.datetime.now().strftime(
                    "%Y-%m-%m %H:%M:%S"
                )
            if details:
                todo.details = details
                todo.last_modified_at = datetime.datetime.now().strftime(
                    "%Y-%m-%m %H:%M:%S"
                )
            return todo
    if not found:
        raise HTTPException(status_code=404, detail="No record exists")


@app.delete("/todos/delete/{id}", status_code=204)
async def delete_todo_task(id: int):
    found = False
    for todo in todolist:
        if todo.id == id:
            found = True
            todolist.remove(todo)
    if not found:
        raise HTTPException(status_code=404, detail="No record exists")


@app.put("/todos/setstatus/{id}/{status}", response_model=Todo)
async def set_todo_task_status(id: int, status: Statuses):
    found = False
    for todo in todolist:
        if todo.id == id:
            found = True
            todo.status = status.value
            return todo

    if not found:
        raise HTTPException(status_code=404, detail="No record exists")


@app.get("/todos/alltodos/{status}", response_model=list[Todo])
async def get_todo_tasks_by_status(status: Statuses):
    return [todos for todos in todolist if todos.status == status.value]
