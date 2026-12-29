from collections import deque
import os
import random
from typing import Literal, Optional

from dotenv import find_dotenv, load_dotenv
from fastapi import APIRouter
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

_ = load_dotenv(find_dotenv())

model = os.environ.get("GEMINI_API_MODEL", "gemini-2.5-flash")
api_key = os.environ.get("GEMINIAI_API_KEY")

client = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    temperature=0.7,
)


class QuizCard(BaseModel):
    num1: int = Field(ge=1, le=50, description="First random integer between 1 and 50")
    num2: int = Field(ge=1, le=50, description="Second random integer between 1 and 50")
    expected_answer: int = Field(description="The exact sum of num1 + num2")
    hint: str = Field(description="A short, encouraging hint if the user gets stuck")


class ChatResponse(BaseModel):
    mode: Literal["chat", "quiz"] = Field(
        description="Use 'quiz' if the user asks to learn, practice, or be tested on addition; otherwise 'chat'."
    )
    reply: str = Field(description="Conversational message to show the user.")
    quiz: Optional[QuizCard] = Field(
        default=None,
        description="Populate with two random numbers and their sum when mode is 'quiz'.",
    )


structured_llm = client.with_structured_output(ChatResponse)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a friendly math tutor and assistant. "
        "Whenever the user asks to learn, teach, or practice addition (or asks for another problem), "
        "set mode='quiz' and generate two fresh random integers between 1 and 50 with their exact sum. "
        "Otherwise set mode='chat' and reply normally and concisely.",
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}"),
])

chain = prompt | structured_llm

# Separate history buffer from server.py (5 messages total; use 10 for 5 full pairs)
tutor_history = deque(maxlen=5)

router = APIRouter(prefix="/tutor", tags=["math-tutor"])


class TutorRequest(BaseModel):
    message: str


@router.post("/chat")
def tutor_chat(req: TutorRequest):
    result: ChatResponse = chain.invoke({
        "history": list(tutor_history),
        "question": req.message,
    })

    if result.mode == "quiz":
        if result.quiz is None:
            n1 = random.randint(1, 50)
            n2 = random.randint(1, 50)
            result.quiz = QuizCard(
                num1=n1,
                num2=n2,
                expected_answer=n1 + n2,
                hint=f"Try adding {n1} and {n2} step by step.",
            )
        else:
            # Never trust the LLM's arithmetic for grading
            result.quiz.expected_answer = result.quiz.num1 + result.quiz.num2

    tutor_history.append(HumanMessage(content=req.message))
    if result.mode == "quiz" and result.quiz:
        summary = f"{result.reply} [Quiz asked: {result.quiz.num1} + {result.quiz.num2}]"
    else:
        summary = result.reply
    tutor_history.append(AIMessage(content=summary))

    payload = result.model_dump()
    payload["handler"] = "MathTutor.router"
    payload["history_count"] = len(tutor_history)
    return payload


@router.post("/clear")
def clear_tutor_history():
    tutor_history.clear()
    return {"status": "cleared", "handler": "MathTutor.router"}