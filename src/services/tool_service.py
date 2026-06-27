from ..tools.time_tool import get_time
from ..tools.summary_tool import get_summary
from ..tools.list_chat_tool import list_chats
from ..tools.terminal_tool import open_terminal, run_command, clear_terminal

TOOLS = {
    "get_time" : get_time,
    "get_summary" : get_summary,
    "list_chats" : list_chats,
    "open_terminal" : open_terminal,
    "run_command" : run_command,
    "clear_terminal" : clear_terminal
}