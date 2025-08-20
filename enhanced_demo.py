import os
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq 

from dotenv import load_dotenv
load_dotenv()
import asyncio

async def run_demo():
    """Enhanced demo showcasing all MCP servers working together"""
    
    print("🤖 Starting Enhanced MCP Demo...")
    print("=" * 50)
    
    # Multi-server MCP client with expanded capabilities
    client = MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathserver.py"],
                "transport":"stdio",
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable_http",
            },
            "file_ops":{
                "url":"http://localhost:8001/mcp",
                "transport":"streamable_http",
            },
            "web_scraper":{
                "url":"http://localhost:8002/mcp",
                "transport":"streamable_http",
            },
            "task_manager":{
                "url":"http://localhost:8003/mcp",
                "transport":"streamable_http",
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model="llama3-8b-8192")
    agent = create_react_agent(model=model, tools=tools)

    # Demo scenarios
    scenarios = [
        {
            "name": "🧮 Mathematical Operations",
            "query": "Calculate (25 * 4) + (100 / 5) and tell me the result"
        },
        {
            "name": "🌤️ Weather Information", 
            "query": "What's the weather like in London?"
        },
        {
            "name": "📋 Task Management",
            "query": "Add a task called 'Review project code' with high priority, then show me a summary of all tasks"
        },
        {
            "name": "📁 File Operations",
            "query": "Create a file called 'demo_results.txt' with content 'MCP Demo Results: All systems working!' then list the current directory"
        },
        {
            "name": "🌐 Web Operations",
            "query": "Check the status of the website https://httpbin.org/status/200"
        },
        {
            "name": "🔗 Multi-Tool Integration",
            "query": "Get the current task summary, save it to a file called 'task_summary.txt', then list all files in the directory to confirm it was created"
        }
    ]

    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{i}. {scenario['name']}")
        print("-" * 40)
        print(f"Query: {scenario['query']}")
        print("Response:", end=" ")
        
        try:
            response = await agent.ainvoke(
                {"messages": [{"role": "user", "content": scenario['query']}]}
            )
            print(response['messages'][-1].content)
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("\n" + "="*50)
        await asyncio.sleep(1)  # Small delay between operations

    print("\n🎉 Demo completed! Your MCP system is working with multiple servers!")

if __name__ == "__main__":
    asyncio.run(run_demo())
