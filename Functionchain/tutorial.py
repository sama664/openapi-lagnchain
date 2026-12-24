from langchain.tools import tool
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from temparature_tools import get_current_temperature as weather_search
from wiki_tools import search_wikipedia

from gemini_api_call import GeminiClient

from langchain.agents import create_tool_calling_agent, AgentExecutor

model = GeminiClient.get_gem_token()
# Test your model each time you run the code to ensure it is working correctly
# response=model.invoke("what is 2+2?")
# print(response)

# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a + b

@tool
def divide(a: int, b: int) -> float:
    """Divide `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a / b

# Augment the LLM with tools
tools = [add, multiply, divide, weather_search, search_wikipedia]
tools_by_name = {tool.name: tool for tool in tools}
model_with_tools = model.bind_tools(tools)
print("Tools available:", tools_by_name.keys())

prompt = ChatPromptTemplate.from_template(
    "Can you calculate the {operation} {a} and {b}? "
)
prompt2= ChatPromptTemplate.from_template(
    "how is weather today in {city}?"
)
output_parser = StrOutputParser()
chain= prompt|model_with_tools
chain2= prompt2|model| output_parser
response=chain.invoke({"operation":"multiply", "a": 5, "b": 10})
response2=chain2.invoke({"city":"Bangalore"})

print("Response from model with tools for calculator prompt:", response)
print("Response from model with tools:", response2)

print(weather_search.invoke({"latitude": 37.7749, "longitude": -122.4194}))

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(model_with_tools, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

response = agent_executor.invoke({"input": "Your prompt here"})
print(response["output"])