from fastapi import FastAPI

app = FastAPI(title="AI Resume Builder", version="3.33", description="Chat with AI and get best ATS Friendly Resume")

@app.get("/")
def index():
    print("server running...")