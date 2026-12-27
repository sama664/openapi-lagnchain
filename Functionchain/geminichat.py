import os
from dotenv import load_dotenv, find_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

_ = load_dotenv(find_dotenv())

model = os.environ.get("GEMINI_API_MODEL", "gemini-2.5-flash")
api_key = os.environ.get("GEMINIAI_API_KEY")

client = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

prompt = ChatPromptTemplate.from_template(
    "{question}"
)
outputpasrser = StrOutputParser()


chain= prompt | client | outputpasrser
response= chain.invoke({"question":"Tell me 2 random number and get result in add"})
print(response)