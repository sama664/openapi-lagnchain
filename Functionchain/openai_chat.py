import openai
from openai import OpenAI
import os
import re
import httpx
import os

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']



client= OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],  # Must be an OpenAI key (sk-...), not a Gemini key
    base_url="https://api.openai.com/v1",
)

chat_completion = client.chat.completions.create(
    model="gpt-6.3-astra",
    messages=[{"role": "user", "content": "Write a one-sentence bedtime story about a unicorn."}]
)

print(chat_completion.choices[0].message.content)





