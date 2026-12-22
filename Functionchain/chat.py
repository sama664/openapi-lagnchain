import os
import openai
import json


from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
openai.api_key = os.environ['OPENAI_API_KEY']

def my_calculate(a, b):
    return a + b



if __name__ == "__main__":
    a = 5
    b = 7
    result = my_calculate(a, b)
    print(f"The sum of {a} and {b} is: {result}")