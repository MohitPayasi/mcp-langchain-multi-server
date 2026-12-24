from dotenv import load_dotenv
load_dotenv()
import asyncio
import os
import sys

from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent


async def main():
    os.environ["LANGSMITH_TRACING"] = "true"
    os.environ["LANGSMITH_PROJECT"] = "Blog_Agentic"

    mathserver_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mathserver.py")
    client = MultiServerMCPClient({
        "math": {
            "command": sys.executable,
            "args": [mathserver_path],
            "transport": "stdio",
        },
        "weather": {
            "url": "http://localhost:8000/mcp",
            "transport": "streamable-http",
        },
    })

    tools = await client.get_tools()
    print("Tools:", [tool.name for tool in tools])
    model = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))

    agent = create_react_agent(model, tools)
    math_response = await agent.ainvoke(
        {"messages": [HumanMessage(content="What is 10 + 10 * 12?")]}
    )
    print("MATH RESULT:", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke(
        {"messages": [HumanMessage(content="What is the weather in Bhopal?")]}
    )
    print("WEATHER RESULT:", weather_response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())












































