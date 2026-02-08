import random
from fastmcp import FastMCP

# Create remote MCP server with SSE transport
mcp = FastMCP("Simple Calculator Server")


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Sum of the two numbers
    """
    return a + b


@mcp.tool()
def generate_random_number(min_value: int = 0, max_value: int = 100) -> int:
    """Generate a random number within a specified range.
    
    Args:
        min_value: Minimum value (inclusive), default 0
        max_value: Maximum value (inclusive), default 100
    
    Returns:
        Random integer between min_value and max_value
    """
    return random.randint(min_value, max_value)


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8000)
