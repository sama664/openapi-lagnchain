from langchain_core.output_parsers import StrOutputParser

from temparature_tools import get_current_temperature
from wiki_tools import search_wikipedia
from gemini_api_call import GeminiClient
from langchain.prompts import ChatPromptTemplate


tools = [get_current_temperature, search_wikipedia]
model= GeminiClient.get_gem_token()
prompt= ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("user", "{input}")
])
chain= prompt|model |StrOutputParser()

response=chain.invoke({"input":"What is the weather in SFO?"})


if __name__ == "__main__":
    print(response)
