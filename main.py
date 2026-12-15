
from mcp.server.fastmcp import FastMCP

# Create MCP Server
mcp = FastMCP("Calculator Server")


# Addition Tool
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# Subtraction Tool
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract second number from first number."""
    return a - b


# Multiplication Tool
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# Division Tool
@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide first number by second number."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Power Tool
@mcp.tool()
def power(a: float, b: float) -> float:
    """Calculate first number raised to the power of second number."""
    return a ** b


if __name__ == "__main__":
    print("Starting Calculator MCP Server...")
    mcp.run()
