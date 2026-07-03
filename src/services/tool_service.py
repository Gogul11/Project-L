from ..tools.time_tool import get_time
from ..tools.summary_tool import get_summary
from ..tools.list_chat_tool import list_chats
from ..tools.terminal_tool import (
    open_terminal,
    run_command,
    clear_terminal,
)

TOOLS = {
    "get_time": {
        "description": "Returns the current system date and time.",
        "parameters": {},
        "function": get_time,
    },

    "get_summary": {
        "description": "Returns a summary of a chat using its chat ID.",
        "parameters": {
            "chat_id": {
                "type": "integer",
                "description": "The ID of the chat to summarize."
            }
        },
        "function": get_summary,
    },

    "list_chats": {
        "description": "Returns the list of all available chats with their IDs and titles.",
        "parameters": {},
        "function": list_chats,
    },

    "open_terminal": {
        "description": "Creates and opens a new terminal session.",
        "parameters": {
            "session_name": {
                "type": "string",
                "description": "A unique and meaningful name for the new terminal session."
            }
        },
        "function": open_terminal,
    },

    "run_command": {
        "description": "Executes a shell command inside an existing terminal session.",
        "parameters": {
            "command": {
                "type": "string",
                "description": "The shell command to execute."
            },
            "session_name": {
                "type": "string",
                "description": "The name of the existing terminal session."
            }
        },
        "function": run_command,
    },

    "clear_terminal": {
        "description": "Closes or clears an existing terminal session.",
        "parameters": {
            "session_name": {
                "type": "string",
                "description": "The name of the terminal session to close."
            }
        },
        "function": clear_terminal,
    },
}

def get_tool_schema():
    schemas = []

    for name, tool in TOOLS.items():
        schemas.append({
            "type": "function",
            "function": {
                "name": name,
                "description": tool["description"],
                "parameters": {
                    "type": "object",
                    "properties": tool["parameters"],
                    "required": list(tool["parameters"].keys())
                }
            }
        })

    return schemas