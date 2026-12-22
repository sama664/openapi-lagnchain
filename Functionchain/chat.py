import os
import openai
import json


from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']

def my_calculate(a, b):
    return a + b
def my_weather_search(location,unit="fahrenheit"):
    """Weather for some location provided by user"""
    weather_information= {
        "location": location,
        "temparature": "77",
        "unit": unit,
        "forecast": ["sunny", "windy"],
    }
    return json.dumps(my_weather_search)

# define a function
functions = [
    {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
            },
            "required": ["location"],
        },
    }
]
message=[
    {
        "role": "user",
        "content": "What's the weather like in Boston?"
    }
]
#
# Call the ChatCompletion endpoint
response = openai.ChatCompletion.create(
    # OpenAI Updates: As of June 2024, we are now using the GPT-3.5-Turbo model
    model="gpt-6.3-astra",
    messages=message,
    functions=functions
)

if __name__ == "__main__":
   print(response)
