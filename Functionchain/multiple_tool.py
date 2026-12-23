from langchain_core.prompts import ChatPromptTemplate

from temparature_tools import get_current_temperature
from wiki_tools import search_wikipedia
from gemini_api_call import GeminiClient

tools = [get_current_temperature, search_wikipedia]

response = tools[0].run({"latitude": 37.7749, "longitude": -122.4194})
response_wiki = tools[1].run({"query": "langchain"})
# Note: For single-argument tools, tools[1].run("Python programming language") also works


# print(response)
# print(response_wiki)

model = GeminiClient.get_gem_token()
cri_response = model.invoke("Who scored 100 centuries in cricket?")
print("this is without tools",cri_response)
model_with_tools = model.bind_tools(tools)

prompt = "What is the current temperature in San Francisco and tell me about LangChain?"

response = model_with_tools.invoke(prompt)

prompt_template = ChatPromptTemplate.from_template(
    "Telll me on below subject {subject}"
)

chain= prompt_template|model_with_tools

response_chain=chain.invoke({"subject":"who scored 100 centuries in cricket"})
print("this is on dynamic tool",response_chain)