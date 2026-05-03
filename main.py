from fastmcp import FastMCP
import random
import json

# Create the fastMCp Server instance
mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a:int, b:int) -> int:
    """ Add two number together
    Args:
        a:First number
        b:Second number
    Return:
       The sum of a and b    
    """
    return a+b

@mcp.tool
def random_number(min_val: int =1 , max_val: int = 100) -> int:
    """Gnerate a random number within a range.
    Args:
        min_val:Minimum value (default: 1)
        max_val:Maximum value (default: 100)
    Return:
        A random interger between min_val and max_val    
    """
    return random.randint(min_val,max_val)

#start ther server
if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
