from fastapi import FastAPI
from app.routes import user, task

app = FastAPI(title="Task Manager API")

# Register routes
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(task.router, prefix="/tasks", tags=["Tasks"])

@app.get("/")
def root():
    return {"message": "Welcome to Task Manager API 🚀"}
