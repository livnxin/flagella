from langchain.agents import create_agent
from langchain.mcp import MCPAdapter

from fastmcp.client import Client
from fastmcp.client.group import ClientGroup
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter


async def main():
    # TODO : the MCP servers are currently hardcoded. Ideally it should be moved to configuration file and no longer hardcoded
    # TODO : Add authentication to the mcp servers

    github_url = "https://api.githubcopilot.com/mcp/"
    group = ClientGroup(
        {
            "github": Client(github, mode="auto", cache=True),
        }
    )

    # TODO: model is currently hardcoded and so is the system_prompt. Ideally it should be inside a configurable file.
    # This will allow flexibility for the end users to specify the models and system_prompt that they need

    async with MCPAdapter(group) as adapter:
        tools = await adapter.list_tools()
        agent = create_agent(
            model="ollama:qwen3.5:2b",
            tools=tools,
            system_prompt="You are a code reviewer for a github repository. Any finding are to be made as github issues",
        )
        result = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": "Please review"}
                ]
            }
        )
        print(result["messages"][-1].content_blocks)
