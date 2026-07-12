import json

from agents.tool_router import route_tool
from services.ollama_client import ask_ollama
from services.tool_selector import select_tool


def process_request(user_message: str, history=None):

    # Old router (fallback)
    tool_result = route_tool(user_message)

    if tool_result is not None:
        return tool_result

    try:

        tool = json.loads(select_tool(user_message))

        command = tool["command"]

        return route_tool(command)

    except Exception:

        return ask_ollama(user_message, history)