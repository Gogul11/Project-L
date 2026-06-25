from ..repository.chat_repository import Chat_repository

async def list_chats(**args):
    repo = Chat_repository()

    chats = await repo.list_chats(**args)

    return chats
