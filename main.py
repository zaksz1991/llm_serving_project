from fastapi import FastAPI
from pydantic import BaseModel
from models import get_response

app = FastAPI()

class ChatRequest(BaseModel):
    user_input: str
    system_prompt: str

@app.post("/chat")
async def chat(request: ChatRequest):
    reply = get_response(request.user_input, request.system_prompt)
    return {"reply": reply}