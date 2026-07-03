import asyncio

from .model_service import model_service
from .summarize_service import summary_service
from ..log_service import write_log
from ..repository.chat_repository import Chat_repository

repo = Chat_repository()
class chat_memory_service:
    def __init__(self, msg_len):
        self.MAX_MESSAGES = msg_len
        self.THRESHOLD = msg_len // 2
        self.conversation = []
        self.summary = ""
        self.summary_running = asyncio.Lock()
        self.title_fixed = False
        self.summary_service = summary_service()
        self.memory_lock = asyncio.Lock()

    async def add_user_message(self, msg, chat_id):
        async with self.memory_lock:
            self.conversation.append({
                "role" : "user",
                "content" : msg
            })

        asyncio.create_task(
            repo.add_chat_message({
                "role" : "user",
                "content" : msg
            }, chat_id)
        )
    
    async def add_assistant_message(self, msg, chat_id):
        async with self.memory_lock:
            self.conversation.append({
                "role" : "assistant",
                "content" : msg
            })
        
        asyncio.create_task(
            repo.add_chat_message({
                "role" : "assistant",
                "content" : msg
            }, chat_id)
        )

    def get_conversation(self):
        return self.conversation[-self.MAX_MESSAGES:]
    
    async def update_summary_if_needed(self, chat_id):
        async with self.summary_running:
            if not self.title_fixed and len(self.conversation) >= 6:
                if(await repo.get_chat_title(chat_id) == "New L"):
                    title = await self.summary_service.generate_title(self.conversation)

                    await repo.update_chat_title(title, chat_id)

                self.title_fixed = True

            if(len(self.conversation) >= self.MAX_MESSAGES):
                write_log(1, "Summary Updated")
               
                
                old_messages = self.conversation[:self.THRESHOLD]
                new_summary = await self.summary_service.summarize(self.summary, old_messages, chat_id)

                self.summary = new_summary

                self.conversation = self.conversation[self.THRESHOLD:]
            
        
    async def build_context(self):
        async with self.memory_lock:
            messages = [{
                "role" : "system",
                "content" : "Your name HAM and you are a helpful personal AI assistant. Be friendly, accurate, and concise. Use the conversation history to maintain context, ask for clarification when needed, and use available tools only when necessary. Never make up information or tool results."
            }]

            if self.summary:
                messages.append({
                    "role" : "system",
                    "content" : f"Conversation Summary :{self.summary}"
                })
            
            messages.extend(self.get_conversation())

        return messages