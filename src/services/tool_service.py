from ..tools.time_tool import get_time
from ..tools.summary_tool import get_summary
from ..tools.list_chat_tool import list_chats
from ..tools.terminal_tool import (
    open_terminal,
    run_command,
    clear_terminal,
)
from ..tools.reminder_tool import create_reminder

TOOLS = [
    get_time,
    list_chats,
    get_summary,
    open_terminal,
    run_command,
    clear_terminal
]

TOOL_MAP = {tool.name: tool for tool in TOOLS}