
from langchain_core.tools import BaseTool, tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply a * b and returns the result

    Args:
        a: int multiplicand
        b: int multiplier

    Returns:
        the resulting int of the equation a * b
    """
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Add a + b and returns the result

    Args:
        a: int for add with b
        b: int to add with a

    Returns:
        the resulting int of the add a + b
    """
    return a + b

TOOLS: list[BaseTool] = [multiply, add]
TOOLS_BY_NAME: dict[str, BaseTool] = {tool.name: tool for tool in TOOLS}
