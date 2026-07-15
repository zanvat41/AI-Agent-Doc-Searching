from fastapi import FastAPI
from app.routes.chat import router

app = FastAPI(title="Doc Searching AI Agent Demo")
app.include_router(router)

@app.get("/")
def root():
    return {"msg": "AI Agent Running"}