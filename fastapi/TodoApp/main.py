from fastapi import FastAPI
import models
from database import engine
from routers import auth, todos, admin, users

app = FastAPI(
    title="Task API",
    description="Create an account, sign in and manage a personal task list. Priorities range from 1 to 5.",
    version="1.0.0",
)

models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)
