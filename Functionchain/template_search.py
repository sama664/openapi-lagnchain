from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from gemini_api_call import GeminiClient


class CompanyExplorer:
    def __init__(self):
        # Fetches the already-configured model without repeating setup
        self.model = GeminiClient.get_gem_token()
        self.prompt = ChatPromptTemplate.from_template(
            "Tell me about different model for this company {company}"
        )
        self.chain = self.prompt | self.model | StrOutputParser()

    def run(self, company: str) -> str:
        return self.chain.invoke({"company": company})


# Usage
explorer = CompanyExplorer()
print(explorer.run("Google"))
