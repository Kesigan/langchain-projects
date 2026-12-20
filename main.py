from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tavily_client = TavilyClient()


# @tool
# def search(query: str) -> str:
#     """Search the web for information based on the provided query.

#     Args:
#         query (str): The search query.

#     Returns:
#         str: The search results or relevant information.
#     """
#     print(f"Searching for: {query}")
#     return tavily_client.search(query)


llm = ChatOpenAI(model="gpt-4o", temperature=0)
tools = [TavilySearch()]
agent = create_agent(llm, tools)


def main():
    print("Hello from langchain-projects!")
    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="search 3 job posting for AI engineer who use langchain in the chennai area of linkedin and list thier details"
            )
        }
    )
    print(f"Agent response: {result}")


if __name__ == "__main__":
    main()
