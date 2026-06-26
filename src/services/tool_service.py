from ..tools.time_tool import get_time
from ..tools.summary_tool import get_summary
from ..tools.list_chat_tool import list_chats
from ..tools.terminal_tool import open_terminal, new_terminal_session

TOOLS = {
    "get_time" : get_time,
    "get_summary" : get_summary,
    "list_chats" : list_chats,
    "new_terminal_session" : new_terminal_session,
    "open_terminal" : open_terminal
}