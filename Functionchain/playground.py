import os
import openai
from langchain.prompts import ChatPromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
#local mode
# from langchain_ollama import ChatOllama

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']

prompt_template = ChatPromptTemplate.from_template(
" Tell me a joke on {topic}"
)
model= ChatOpenAI()
#local mode
# llm = ChatOllama(model="llama3.2", temperature=0)
output_parser = StrOutputParser()

chain=prompt_template|model|output_parser

response=chain.invoke({"topic":"programming"})

if __name__ == "__main__":
    print(response)