from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from gemini_api_call import GeminiClient
from pydantic import BaseModel, Field
from langchain.utils.openai_functions import convert_pydantic_to_openai_function
from openai import OpenAI


class weatherInput(BaseModel):
    """Get weather information for a given city"""
    city: str = Field(description="City name for weather information")

# weather_function = convert_pydantic_to_openai_function(weatherInput)
#
# print(weather_function)
# model = OpenAI(model="gpt-6.3-astra", api_key=os.environ['OPENAI_API_KEY'])
# response=model.invoke("what weather in bangalore?", functions=[weather_function])
#
# model_with_function = model.bind(functions=[weather_function])
#
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant"),
#     ("user", "{input}")
# ])



# Gemini companion model is used to invoke the function with the input data


class WeatherSearch(BaseModel):
    """Call this with an airport code to get the weather at that airport."""
    airport_code: str = Field(description="Airport code to get weather for")

model = GeminiClient.get_gem_token()

# Replaces model.bind(functions=[WeatherSearch])
model_with_tools = model.bind_tools([WeatherSearch])

response = model_with_tools.invoke("What is the weather in SFO?")
print(response)




