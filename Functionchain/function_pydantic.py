from gemini_api_call import GeminiClient
from pydantic import BaseModel, Field
from langchain.utils.openai_functions import convert_pydantic_to_openai_function

model = GeminiClient.get_gem_token()

class weatherInput(BaseModel):
    """Get weather information for a given city"""
    city: str = Field(..., description="City name for weather information")

weather_function = convert_pydantic_to_openai_function(weatherInput)

print(weather_function)