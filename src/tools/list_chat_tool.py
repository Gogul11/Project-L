from ..repository.chat_repository import Chat_repository
from langchain_core.tools import tool

@tool
async def list_chats():
    """List all the chats of the user"""
    repo = Chat_repository()

    chats = await repo.list_chats()

    return chats
