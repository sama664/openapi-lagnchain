import os
from gemini_api_call import GeminiClient
from langchain.agents import tool

model = GeminiClient.get_gem_token()

@tool
def search(query: str) -> str:
    """Search for weather online"""
    return "42f"
print(search.name,search.description,search.args)

print("Banagalore",search.run("What is the weather in Bangalore?"))
print("SFO",search.run("What is the weather in SFO?"))