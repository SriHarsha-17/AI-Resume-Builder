from fastapi import FastAPI
from controller.auth import auth_router
from controller.resume import chat_router

app = FastAPI(title="AI Resume Builder", version="3.33", description="Chat with AI and get best ATS Friendly Resume")

app.include_router(auth_router)
app.include_router(chat_router)


@app.get("/")
def index():
    print("server running...")
    return "Server running..."

