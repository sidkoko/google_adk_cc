from datetime import datetime
from google.adk.agents import Agent
from google.adk.tools import google_search

def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS
    """
    return {
        # always give a structured return statement so that adk doesnt return a general answer. 
        # always return a dictionary 
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

root_agent = Agent(
    name="tool_agent",
    model="gemini-2.0-flash",
    description="Tool agent",
    instruction="""
    You are a helpful assistant that can use the following tools:
    - get_current_time
    """,
    # tools=[google_search]
    tools=[get_current_time]
    # tools=[google_search, get_current_time], # <--- Doesn't work
    # cannot add in built-in tools with custom tools.
)