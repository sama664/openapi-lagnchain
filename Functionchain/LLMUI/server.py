from collections import deque
import os
from pathlib import Path

from dotenv import find_dotenv, load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

from math_tutor import router as tutor_router

_ = load_dotenv(find_dotenv())

model = os.environ.get("GEMINI_API_MODEL", "gemini-2.5-flash")
api_key = os.environ.get("GEMINIAI_API_KEY")

client = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Keep answers concise."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}"),
])

chain = prompt | client | StrOutputParser()

# Keeps the last 5 message entries (change to 10 for 5 full user/assistant pairs)
history = deque(maxlen=5)

app = FastAPI(title="Gemini Chat + Math Tutor")
app.include_router(tutor_router)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def read_index():
    return FileResponse(Path(__file__).parent / "index.html")


@app.post("/chat")
def chat(req: ChatRequest):
    response = chain.invoke({
        "history": list(history),
        "question": req.message,
    })

    history.append(HumanMessage(content=req.message))
    history.append(AIMessage(content=response))

    return {"reply": response, "history_count": len(history)}


@app.post("/clear")
def clear_chat():
    history.clear()
    return {"status": "cleared"}