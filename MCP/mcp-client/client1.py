import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage
import json

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
print("Groq API Key:", groq_api_key)

SERVERS = { 
    "math": {
        "transport": "stdio",
        "command": "/Users/prateeks/.local/bin/uv",
        "args": [
            "run",
            "fastmcp",
            "run",
            "/Users/prateeks/Documents/Work/CampusX/MCP/mcp-client/main.py"
       ]
    },
    "expense": {
        "transport": "streamable_http",  # if this fails, try "sse"
        "url": "https://inappropriate-gold-fish.fastmcp.app/mcp"
    },
    "manim-server": {
        "transport": "stdio",
        "command": "/Users/prateeks/Documents/Work/CampusX/MCP/mcp-client/.venv/bin/python3",
        "args": [
        "/Users/prateeks/Documents/Work/CampusX/MCP/expense-tracker-mcp-server/manim-mcp-server/src/manim_server.py"
      ],
        "env": {
        "MANIM_EXECUTABLE": "/Users/prateeks/Documents/Work/CampusX/MCP/expense-tracker-mcp-server/.venv/bin/manim"
      }
    }
}

async def main():
    
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()


    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print("Available tools:", named_tools.keys())

    llm = ChatGroq(model="openai/gpt-oss-20b",api_key=groq_api_key)
    llm_with_tools = llm.bind_tools(tools)

    # prompt = "Draw a triangle rotating in place using the manim tool."
    prompt = "What is the product of 12 and 15 using math tool."
    # prompt = "Add an expense - Rs 800 for groceries yesterday."

    response = await llm_with_tools.ainvoke(prompt)
    # print("Response: ", response)

    if not getattr(response, "tool_calls", None):
        print("\nLLM Reply:", response.content)
        return

    tool_messages = []
    for tc in response.tool_calls:
        selected_tool = tc["name"]
        selected_tool_args = tc.get("args") or {}
        selected_tool_id = tc["id"]

        result = await named_tools[selected_tool].ainvoke(selected_tool_args)
        tool_messages.append(ToolMessage(tool_call_id=selected_tool_id, content=json.dumps(result)))
        

    final_response = await llm_with_tools.ainvoke([prompt, response, *tool_messages])
    print(f"Final response: {final_response.content}")


if __name__ == '__main__':
    asyncio.run(main())