import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI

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

print(simple_model.invoke("write three poems in a json blob").content)
