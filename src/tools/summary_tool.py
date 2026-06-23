from ..repository.chat_repository import Chat_repository

async def get_summary(chat_id):
    repo = Chat_repository()

    res = await repo.get_chat_summary(chat_id)

    return {
        f"summary of chat id {chat_id}" : res
    }