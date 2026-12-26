# Todo API

A Python backend for personal task lists. Each task belongs to the signed-in user. If Sam requests a task that belongs to River, the API returns `404`, just as it would for a missing task.

[Run locally](#run-locally) · [Try a request](#try-a-request) · [Run the tests](#run-the-tests) · [Source](fastapi/TodoApp)

![Swagger UI showing registration, login, task management, administrator and account routes](docs/images/swagger.png)

## Run locally

From the repository root, use Python 3.15 and a virtual environment. The commands below use macOS or Linux.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd fastapi/TodoApp
python -m uvicorn main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs). SQLAlchemy creates the SQLite tables in `todosapp.db` in the working directory.

The app generates a signing key at startup, so restarting the server invalidates existing tokens. To keep sessions across restarts, set `TODO_SECRET_KEY` to a private random value in the server environment before starting Uvicorn. Access tokens expire after 20 minutes.

## Try a request

1. In Swagger UI, expand **POST /auth/**, select **Try it out** and register a local account. Use a unique username and email, enter a first and last name, and choose a password. Registration assigns the standard user role.
2. Select **Authorize**, enter the username and password, then select **Authorize** and **Close**.
3. Open **POST /todo** and execute the request below. The expected status is `201 Created`.

```json
{
  "title": "Review API documentation",
  "description": "Check the task examples in Swagger UI",
  "priority": 3,
  "complete": false
}
```

4. Execute **GET /** to list your tasks. Use the returned ID for **GET**, **PUT** or **DELETE** at `/todo/{todo_id}`.

![Swagger returns 200 and the signed-in user's task with priority 3 and complete set to false](docs/images/tasks.png)

## How it works

| Component | Responsibility |
| --- | --- |
| [Authentication](fastapi/TodoApp/routers/auth.py) | Hash passwords with bcrypt, validate credentials and issue signed JWTs. |
| [Tasks](fastapi/TodoApp/routers/todos.py) | Validate priorities from 1 to 5 and scope reads and writes to the authenticated owner. |
| [Accounts](fastapi/TodoApp/routers/users.py) | Return public profile fields and check the current password before a change. |
| [Administration](fastapi/TodoApp/routers/admin.py) | Allow accounts provisioned with the admin role to list and delete tasks across users. |

## Run the tests

From the repository root with the virtual environment active, run

```sh
python fastapi/TodoApp/test_api.py -v
```

The tests create a temporary SQLite database. They cover registration, duplicate accounts, login, access restrictions, input validation and the task lifecycle across two accounts.

## Project background

I built this backend while studying [FastAPI – The Complete Course](https://www.udemy.com/course/fastapi-the-complete-course/) by Eric Roby and Chad Darby. This version extends the course exercise with server-assigned roles, filtered profile responses and automated checks for task ownership.
