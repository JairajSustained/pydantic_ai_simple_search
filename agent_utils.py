import os

from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool
from pydantic_ai.mcp import MCPServerStreamableHTTP

load_dotenv()


def get_search_results(query: str):
    agent = Agent(
        "azure:gpt-4.1",
        tools=[tavily_search_tool(os.environ["TAVILY_API_KEY"])],
        system_prompt="Search Tavily for the given query and return the results",
    )
    result = agent.run_sync(query)

    return result.output


def get_search_results_from_exa(query):
    exa_mcp_server = MCPServerStreamableHTTP(
        url="https://mcp.exa.ai/mcp",
        headers={"Authorization": f"Bearer {os.environ['EXA_API_KEY']}"},
    )
    agent = Agent("azure:gpt-4.1", toolsets=[exa_mcp_server])
    result = agent.run_sync(query)
    return result.output
