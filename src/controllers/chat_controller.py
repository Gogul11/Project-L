import httpx
from ..repository.chat_repository import Chat_repository
from ..services.memory_service import chat_memory_service
from ..log_service import write_log
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage
)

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

async def get_message(chat_id):
    repo = Chat_repository()
    
    message = await repo.get_messages(chat_id)

    return {
        "success" : True,
        "message" : message
    }

async def load_chat(chat_id):
    repo = Chat_repository()
    memory = chat_memory_service(20)

    summary = await repo.get_chat_summary(chat_id)
    messages = await repo.get_recent_messages(chat_id, limit=memory.THRESHOLD)
    
    memory.summary = summary
    for message in messages:
        if message["role"] == "user":
            memory.conversation.append(HumanMessage(message["content"]))

        if message["role"] == "system":
            memory.conversation.append(SystemMessage(message["content"]))

        if message["role"] == "assistant":
            memory.conversation.append(AIMessage(message["content"]))
        
        

    write_log(1, f"New chat {chat_id} loaded \n Summary : {summary} \n messages : {messages}")

    return memory
