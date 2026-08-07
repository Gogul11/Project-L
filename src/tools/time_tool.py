from datetime import datetime
from langchain_core.tools import tool

@tool
def get_time() -> str:
    """Returns the current system date and time."""
    
    return datetime.now().strftime("%A, %d %B %Y %I:%M:%S %p")