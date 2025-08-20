# 🤖 Multi-Server MCP System
## 📁 Files

- `client.py` - Main MCP client with all 5 servers
- `enhanced_demo.py` - Enhanced demo script
- `mathserver.py` - Math operations (stdio)
- `weather.py` - Weather service (HTTP:8000)
- `file_operations.py` - File management (stdio)
- `web_scraper.py` - Web operations (stdio)
- `task_manager.py` - Task management (stdio)ent that coordinates multiple MCP servers for math, weather, file operations, web scraping, and task management.

## 🚀 Quick Start

1. **Setup**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add API Key**
   Create `.env` file:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

3. **Start Servers**
   ```bash
   # Start weather server (in one terminal)
   python weather.py
   
   # Run client with ALL 5 servers (in another terminal)  
   python client.py
   ```

4. **Run Enhanced Demo**
   ```bash
   python enhanced_demo.py
   ```

## � Files

- `enhanced_demo.py` - Main demo
- `start_servers.py` - Start all servers
- `mathserver.py` - Math operations
- `weather.py` - Weather service
- `file_operations.py` - File management
- `web_scraper.py` - Web operations
- `task_manager.py` - Task management

## 💡 Example Queries

- *"Calculate 25 * 4 and create a task with the result"*
- *"Check weather in Paris and save to file"*
- *"List files then create a summary report"*

## �️ Available Tools

**Math**: add, multiply  
**Weather**: get_weather  
**Files**: read, write, list, search  
**Web**: fetch pages, check status  
**Tasks**: create, list, complete, delete

The AI agent automatically selects and chains the right tools for your requests!
