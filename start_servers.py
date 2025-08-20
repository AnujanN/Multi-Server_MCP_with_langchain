#!/usr/bin/env python3
"""
Startup script to launch all MCP servers
"""
import subprocess
import time
import sys
import os

def start_server(script_name, port=None):
    """Start an MCP server"""
    try:
        if port:
            print(f"Starting {script_name} on port {port}...")
        else:
            print(f"Starting {script_name}...")
        
        # Use the virtual environment Python executable
        python_exe = os.path.join(os.getcwd(), "venv", "Scripts", "python.exe")
        if not os.path.exists(python_exe):
            python_exe = sys.executable  # Fallback to current Python
        
        # Start the server in the background
        process = subprocess.Popen([
            python_exe, script_name
        ], cwd=os.getcwd())
        
        if port:
            time.sleep(2)  # Give HTTP servers time to start
            
        return process
    except Exception as e:
        print(f"Error starting {script_name}: {e}")
        return None

def main():
    print("🚀 Starting MCP Multi-Server System...")
    
    servers = []
    
    # Start HTTP servers
    servers.append(start_server("weather.py", 8000))
    servers.append(start_server("file_operations.py", 8001))
    servers.append(start_server("web_scraper.py", 8002))
    servers.append(start_server("task_manager.py", 8003))
    
    print("\n✅ All servers started!")
    print("📋 Server Status:")
    print("  - Math Server: stdio (auto-start)")
    print("  - Weather Server: http://localhost:8000")
    print("  - File Operations: http://localhost:8001")
    print("  - Web Scraper: http://localhost:8002")
    print("  - Task Manager: http://localhost:8003")
    print("\n🎯 Ready to run client.py!")
    print("💡 Press Ctrl+C to stop all servers")
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Stopping all servers...")
        for server in servers:
            if server:
                server.terminate()
        print("✅ All servers stopped!")

if __name__ == "__main__":
    main()
