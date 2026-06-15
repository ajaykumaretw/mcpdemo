import asyncio
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

load_dotenv()

async def main():

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY not found in .env")

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                 # "command": "python",
                #  "args": ["weather.py"],
                # "transport": "http",
                  "url": "http://localhost:8000/mcp",
                  "transport": "streamable_http",
            },
        }
    )

    tools = await client.get_tools()

    print("\nLoaded Tools:")
    for tool in tools:
        print(f"- {tool.name}")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    agent = create_agent(llm, tools)

    print("\n===== MATH TEST =====")

    math_response = await agent.ainvoke(
        {
            "messages": [
                (
                    "user",
                    "Use available tools to calculate 18 multiplied by 12"
                )
            ]
        }
    )

    print(math_response["messages"][-1].content)

    print("\n===== WEATHER TEST =====")

    weather_response = await agent.ainvoke(
        {
            "messages": [
                (
                    "user",
                    "What is the weather in California?"
                )
            ]
        }
    )

    print(weather_response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())