from ..tools.time_tool import get_time
from ..tools.summary_tool import get_summary
from ..tools.list_chat_tool import list_chats
from ..tools.terminal_tool import (
    open_terminal,
    run_command,
    clear_terminal,
)
from ..tools.reminder_tool import create_reminder

TOOLS = {
    "get_time": {
        "description": "Returns the current system date and time.",
        "category" : "utility",
        "parameters": {},
        "function": get_time,
    },

    "get_summary": {
        "description": "Returns a summary of a chat using its chat ID.",
        "category" : "utility",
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
        "category" : "utility",
        "parameters": {},
        "function": list_chats,
    },

    "open_terminal": {
        "description": "Creates and opens a new terminal session.",
        "category" : "terminal",
        "parameters": {
            "session_name": {
                "type": "string",
                "description": "A unique and meaningful name for the new terminal session."
            }
        },
        "function": open_terminal,
    },

    "run_command": {
        "description": "Executes a shell command inside an existing terminal session. Do not create a new session",
        "category" : "terminal",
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
        "required" : ["command"],
        "function": run_command,
    },

    "clear_terminal": {
        "description": "Closes or clears an existing terminal session.",
        "category" : "terminal",
        "parameters": {
            "session_name": {
                "type": "string",
                "description": "The name of the terminal session to close."
            }
        },
        "function": clear_terminal,
    },
    # "create_reminder" : {
    #     "description" : "Creates remainder of an task",
    #     "category" : "user",
    #     "parameters" : {
    #         "chat_id" : {"type" : "string", "description" : "Id of chat"},
    #         "message" : {"type" : "message", "description" : "User query"},
    #         "minutes"
    #     }
    # }
}

def get_tool_schema():
    schemas = []

    for name, tool in TOOLS.items():
        schemas.append({
            "type": "function",
            "function": {
                "name": name,
                "description": tool["description"],
                "category" : tool["category"],
                "parameters": {
                    "type": "object",
                    "properties": tool["parameters"],
                    "required": tool.get("required", [])
                }
            }
        })

    return schemas