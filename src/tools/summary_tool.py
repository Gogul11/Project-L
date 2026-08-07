from ..repository.chat_repository import Chat_repository
from langchain.tools import tool

@tool
async def get_summary(chat_id : str) -> str:
    """Return the saved summary of a chat given its chat ID."""
    
    repo = Chat_repository()

    res = await repo.get_chat_summary(chat_id)

    if not res:
        return f"No summary found for chat '{chat_id}'."


    return f"Summary of {chat_id} : {res}"