import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser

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

# print(simple_model.invoke("write three poems in a json blob").content)

prompt_template = ChatPromptTemplate.from_template(
    "Tell me about different model for this company {company}"
)

chain=prompt_template|simple_model|StrOutputParser()

response=chain.invoke({"company":"Google"})

if __name__ == "__main__":
    print(response)