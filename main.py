from fastapi import FastAPI
from app.routers import model

app = FastAPI()

app.include_router(model.router)


@app.get("/")
def root():
    return [{"message": "welcome to chat-app"}]
