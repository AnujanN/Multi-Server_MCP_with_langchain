from mcp.server.fastmcp import FastMCP
import json
from datetime import datetime, timedelta
import random

mcp = FastMCP("TaskManager")

# Simple in-memory storage (in a real app, you'd use a database)
tasks = []
task_id_counter = 1

@mcp.tool()
def add_task(title: str, description: str = "", priority: str = "medium") -> str:
    """Add a new task to the task list."""
    global task_id_counter
    
    task = {
        "id": task_id_counter,
        "title": title,
        "description": description,
        "priority": priority.lower(),
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "due_date": None
    }
    
    tasks.append(task)
    task_id_counter += 1
    
    return f"Task added successfully! ID: {task['id']}, Title: '{title}'"

@mcp.tool()
def list_tasks(status: str = "all") -> str:
    """List all tasks or filter by status (pending, completed, all)."""
    if not tasks:
        return "No tasks found."
    
    filtered_tasks = tasks
    if status != "all":
        filtered_tasks = [t for t in tasks if t["status"] == status.lower()]
    
    if not filtered_tasks:
        return f"No tasks found with status '{status}'."
    
    result = f"Tasks ({status}):\n"
    for task in filtered_tasks:
        result += f"ID: {task['id']} | {task['title']} | Priority: {task['priority']} | Status: {task['status']}\n"
        if task['description']:
            result += f"  Description: {task['description']}\n"
        result += f"  Created: {task['created_at'][:19]}\n\n"
    
    return result

@mcp.tool()
def complete_task(task_id: int) -> str:
    """Mark a task as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            task["completed_at"] = datetime.now().isoformat()
            return f"Task '{task['title']}' marked as completed!"
    
    return f"Task with ID {task_id} not found."

@mcp.tool()
def delete_task(task_id: int) -> str:
    """Delete a task from the task list."""
    global tasks
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            return f"Task '{deleted_task['title']}' deleted successfully!"
    
    return f"Task with ID {task_id} not found."

@mcp.tool()
def get_task_summary() -> str:
    """Get a summary of all tasks."""
    if not tasks:
        return "No tasks found."
    
    pending = len([t for t in tasks if t["status"] == "pending"])
    completed = len([t for t in tasks if t["status"] == "completed"])
    total = len(tasks)
    
    high_priority = len([t for t in tasks if t["priority"] == "high" and t["status"] == "pending"])
    
    result = f"Task Summary:\n"
    result += f"- Total tasks: {total}\n"
    result += f"- Pending: {pending}\n"
    result += f"- Completed: {completed}\n"
    result += f"- High priority pending: {high_priority}\n"
    
    if high_priority > 0:
        result += f"\n⚠️ You have {high_priority} high priority tasks pending!"
    
    return result

@mcp.tool()
def set_task_priority(task_id: int, priority: str) -> str:
    """Update the priority of a task (low, medium, high)."""
    if priority.lower() not in ["low", "medium", "high"]:
        return "Priority must be 'low', 'medium', or 'high'"
    
    for task in tasks:
        if task["id"] == task_id:
            old_priority = task["priority"]
            task["priority"] = priority.lower()
            return f"Task '{task['title']}' priority changed from '{old_priority}' to '{priority}'"
    
    return f"Task with ID {task_id} not found."

if __name__ == "__main__":
    mcp.run(transport="stdio")
