import os
from xmlrpc import client
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq 

from dotenv import load_dotenv
load_dotenv()
import asyncio

async def main():
    # Multi-server MCP client with all servers working
    client = MultiServerMCPClient(
        {
            "math":{
                "command":"C:/Users/Anujan/Desktop/MCP_with_langchain/venv/Scripts/python.exe",
                "args":["mathserver.py"],
                "transport":"stdio",
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable_http",
            },
            "file_ops":{
                "command":"C:/Users/Anujan/Desktop/MCP_with_langchain/venv/Scripts/python.exe",
                "args":["file_operations.py"],
                "transport":"stdio",
            },
            "web_scraper":{
                "command":"C:/Users/Anujan/Desktop/MCP_with_langchain/venv/Scripts/python.exe", 
                "args":["web_scraper.py"],
                "transport":"stdio",
            },
            "task_manager":{
                "command":"C:/Users/Anujan/Desktop/MCP_with_langchain/venv/Scripts/python.exe",
                "args":["task_manager.py"], 
                "transport":"stdio",
            }
        }
    )

    import os
    os.environ["GROQ_API_KEY"]= os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model = "llama3-8b-8192")
    agent = create_react_agent(
        model=model,
        tools=tools
    )

    # Test mathematical operations
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is (3+5) * 12 and then add 50 to that result?"}]}
    )
    print("Math Response:", math_response['messages'][-1].content)

    # Test weather functionality  
    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is the weather in New York?"}]}
    )
    print("Weather Response:", weather_response['messages'][-1].content)

    # Test task management
    task_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "Add a high priority task: 'Complete MCP project documentation' with description 'Write comprehensive docs for the multi-server MCP system'"}]}
    )
    print("Task Response:", task_response['messages'][-1].content)

    # Test file operations
    file_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "List all files in the current directory"}]}
    )
    print("File Response:", file_response['messages'][-1].content)

    # Complex multi-tool query
    complex_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "Create a task summary report and save it to a file called 'task_report.txt', then tell me what files are now in the directory"}]}
    )
    print("Complex Response:", complex_response['messages'][-1].content)

asyncio.run(main())
