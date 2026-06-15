from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int | str, b: int | str) -> int:
    """
    Add two numbers
    """
    return int(a) + int(b)

@mcp.tool()
def multiply(a: int | str, b: int | str) -> int:
    """
    Multiply two numbers
    """
    return int(a) * int(b)

if __name__ == "__main__":
    mcp.run(transport="stdio")