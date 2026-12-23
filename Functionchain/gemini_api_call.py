import os
from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI


class GeminiClient:
    _model = None  # Class-level cache so .env and client are initialized once

    @classmethod
    def get_gem_token(
            cls,
            model: str = "gemini-3.5-flash-lite",
            temperature: float = 0,
            max_tokens: int = 1000,
    ) -> ChatOpenAI:
        if cls._model is None:
            load_dotenv(find_dotenv(), override=True)
            host = "generativelanguage" + ".googleapis.com"
            full_url = f"https://{host}/v1beta/openai/"

            cls._model = ChatOpenAI(
                temperature=temperature,
                max_tokens=max_tokens,
                model=model,
                api_key=os.environ["GEMINIAI_API_KEY"],
                base_url=full_url,
            )
        return cls._model