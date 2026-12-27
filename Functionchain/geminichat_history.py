from collections import deque
import os

from dotenv import find_dotenv, load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

_ = load_dotenv(find_dotenv())

model = os.environ.get("GEMINI_API_MODEL", "gemini-2.5-flash")
api_key = os.environ.get("GEMINIAI_API_KEY")

client = ChatOpenAI(
    model=model,
    api_key=api_key,
    max_tokens=512,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Keep answers concise."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}"),
])

output_parser = StrOutputParser()
chain = prompt | client | output_parser

# Keeps at most the last 5 message entries (e.g., 2-3 back-and-forth turns)
history = deque(maxlen=5)

print("Type 'exit' or 'quit' to stop.\n")
while True:
    question = input("You: ").strip()
    if not question:
        continue
    if question.lower() in {"exit", "quit"}:
        break

    response = chain.invoke({
        "history": list(history),
        "question": question,
    })
    print("Assistant:", response)

    history.append(HumanMessage(content=question))
    history.append(AIMessage(content=response))