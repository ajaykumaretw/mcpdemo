from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """
    MUST be used whenever the user asks about weather.
    Returns weather information for a location.
    """
    print(print(f"Getting weather for {location}"))
    return f"The weather in {location} is sunny, 30°C."

if __name__ == "__main__":
    mcp.run(transport="streamable-http")