from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(x: int, y: int) -> int:
    """_summary_
    Adds two integers.
    """
    return x + y

@mcp.tool()
def multiply(x: int, y: int) -> int:
    """_summary_
    Multiplies two integers.
    """
    return x * y

if __name__ == "__main__":
    mcp.run(transport="stdio")