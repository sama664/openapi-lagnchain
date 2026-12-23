import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from typing import List
from pydantic import BaseModel, Field
from gemini_api_call import GeminiClient



model = GeminiClient.get_gem_token()

template = ChatPromptTemplate.from_template(
    # "Tell me about cost per model for this company {company}",
    "tell me about weather for city {city}"
)
out_parser = StrOutputParser()
chain= template| model | out_parser

# print(chain.invoke({"company":"Google"}))
# print(chain.invoke({"city":"Bangalore"}))
# let's create a pydantic model for the input data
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

foo_p = pUser(name="Jane", age=32, email="jane@gmail.com")

print(foo_p.name,foo_p.age,foo_p.email)

# lets create a pydantic model for the input data object
class Class(BaseModel):
    students: List[pUser]

obj = Class(
    students=[pUser(name="Jane", age=32, email="jane@gmail.com")]
)

print(obj.students[0].name, obj.students[0].age, obj.students[0].email)