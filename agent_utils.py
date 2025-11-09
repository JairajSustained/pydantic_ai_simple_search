import os

from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

load_dotenv()


def get_search_results(query: str):
    agent = Agent(
        "azure:gpt-4.1",
        tools=[tavily_search_tool(os.environ["TAVILY_API_KEY"])],
        system_prompt="Search Tavily for the given query and return the results",
    )
    result = agent.run_sync(query)

    return result.output
