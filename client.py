
import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

# OpenRouter connection
ai = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)


async def main():

    # Start our Calculator MCP Server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["main.py"],
        cwd=str(Path(__file__).parent)
    )

    print("Connecting to Calculator MCP Server...")

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP connection
            await session.initialize()

            print("MCP Server connected successfully!")

            # Discover available MCP tools
            mcp_tools = await session.list_tools()

            print("\nAvailable MCP Tools:")

            tools = []

            for tool in mcp_tools.tools:
                print("-", tool.name)

                tools.append({
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.inputSchema
                    }
                })

            # Get user input
            question = input("\nAsk your calculator AI: ")

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful calculator assistant. "
                        "Use the available calculator tools for calculations. "
                        "Do not invent calculation results."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]

            # AI tool-calling loop
            for _ in range(5):

                response = ai.chat.completions.create(
                    model=MODEL,
                    messages=messages,
                    tools=tools,
                    tool_choice="auto",
                    max_tokens=1000
                )

                message = response.choices[0].message

                messages.append(message.model_dump(exclude_none=True))

                # If AI wants to call a tool
                if message.tool_calls:

                    for tool_call in message.tool_calls:

                        tool_name = tool_call.function.name

                        import json
                        arguments = json.loads(
                            tool_call.function.arguments
                        )

                        print(f"\nAI is calling: {tool_name}")
                        print("Arguments:", arguments)

                        # Execute tool through MCP
                        result = await session.call_tool(
                            tool_name,
                            arguments
                        )

                        tool_result = "\n".join(
                            item.text
                            for item in result.content
                            if hasattr(item, "text")
                        )

                        print("Tool result:", tool_result)

                        messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": tool_result
                        })

                else:
                    print("\nAI Final Answer:")
                    print(message.content or "No text response received.")
                    break

            else:
                print("\nMaximum tool-calling rounds reached.")


if __name__ == "__main__":
    asyncio.run(main())
