import httpx
from ..repository.chat_repository import Chat_repository

async def create_chat_controller():
    repo = Chat_repository()

    chat_id = repo.create_chat()

    return{
        "success" : True,
        "chat_id" : chat_id
    }
    
async def get_all_chat_controller():
    repo = Chat_repository()

    chats = await repo.get_all_chat()

    return {
        "success" : True,
        "chats" : chats
    }