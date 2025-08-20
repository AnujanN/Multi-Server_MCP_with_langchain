from mcp.server.fastmcp import FastMCP
import os
import json
import csv
from pathlib import Path

mcp = FastMCP("FileOperations")

@mcp.tool()
def read_file_content(file_path: str) -> str:
    """Read and return the content of a text file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """Write content to a file."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        return f"Successfully wrote to {file_path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

@mcp.tool()
def list_directory(directory_path: str) -> str:
    """List all files and directories in a given path."""
    try:
        items = []
        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            item_type = "DIR" if os.path.isdir(item_path) else "FILE"
            size = os.path.getsize(item_path) if os.path.isfile(item_path) else 0
            items.append(f"{item_type}: {item} ({size} bytes)")
        return "\n".join(items)
    except Exception as e:
        return f"Error listing directory: {str(e)}"

@mcp.tool()
def search_files(directory_path: str, pattern: str) -> str:
    """Search for files containing a specific pattern in their names."""
    try:
        matches = []
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                if pattern.lower() in file.lower():
                    matches.append(os.path.join(root, file))
        return "\n".join(matches) if matches else "No files found matching the pattern."
    except Exception as e:
        return f"Error searching files: {str(e)}"

@mcp.tool()
def analyze_csv(file_path: str) -> str:
    """Analyze a CSV file and return basic statistics."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            
        if not rows:
            return "CSV file is empty"
            
        num_rows = len(rows)
        num_columns = len(rows[0].keys())
        column_names = list(rows[0].keys())
        
        result = f"CSV Analysis:\n"
        result += f"- Rows: {num_rows}\n"
        result += f"- Columns: {num_columns}\n"
        result += f"- Column names: {', '.join(column_names)}\n"
        
        # Sample first few rows
        result += f"\nFirst 3 rows:\n"
        for i, row in enumerate(rows[:3]):
            result += f"Row {i+1}: {dict(row)}\n"
            
        return result
    except Exception as e:
        return f"Error analyzing CSV: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
