import openai
from openai import OpenAI
import os

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']

client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],  # Must be an OpenAI key (sk-...), not a Gemini key
    base_url="https://api.openai.com/v1",
)


response = client.responses.create(
    model="gpt-6.3-astra",
    input="Write a one-sentence bedtime story about a unicorn.",
)

print(response.output_text)


if __name__ == "__main__":
    print(response)
