import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from typing import List
from pydantic import BaseModel, Field


def get_gem_token():
    global host
    load_dotenv(find_dotenv(), override=True)
    host = "generativelanguage" + ".googleapis.com"
    full_url = f"https://{host}/v1beta/openai/"
    simple_model = ChatOpenAI(
        temperature=0,
        max_tokens=1000,
        model="gemini-3.5-flash-lite",
        api_key=os.environ["GEMINIAI_API_KEY"],
        base_url=full_url,
    )


get_gem_token()


class User:
    def __init__(self, name: str, age: int, email: str):
        self.name = name
        self.age = age
        self.email = email


ram= User("Ram",10,"s@gmail.com")
print(ram.name,ram.age,ram.email)

class pUser(BaseModel):
    name: str
    age: int
    email: str

syam=pUser("syam",12,"ab.com")

print(syam.name,syam.age,syam.email)