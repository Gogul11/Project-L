from ..repository.chat_repository import Chat_repository

async def get_summary(**args):
    repo = Chat_repository()

    res = await repo.get_chat_summary(**args)

    return {
        f"summary of chat id {args}" : res
    }