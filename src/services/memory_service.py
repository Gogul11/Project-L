import asyncio

from .model_service import model_service
from .summarize_service import summary_service
from ..log_service import write_log
from ..repository.chat_repository import Chat_repository

repo = Chat_repository()
class chat_memory_service:
    conversation = []
    MAX_MESSAGES = 20
    THRESHOLD = 10
    summary = ""
    summary_running = False
    title_fixed = False

    def __init__(self, msg_len):
        self.MAX_MESSAGES = msg_len
        self.THRESHOLD = msg_len // 2
        self.conversation = []
        self.summary = ""
        self.summary_running = False
        self.title_fixed = False

    def add_user_message(self, msg, chat_id):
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
    
    def add_assistant_message(self, msg, chat_id):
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
        if self.summary_running:
            return
        
        if not self.title_fixed and len(self.conversation) >= 6:
            repo = Chat_repository()
            if(await repo.get_chat_title(chat_id) == "New L"):
                title_model = summary_service()
                title = await title_model.generate_title(self.conversation)

                await repo.update_chat_title(title, chat_id)

            self.title_fixed = True


        self.summary_running = True
        try:
            if(len(self.conversation) >= self.MAX_MESSAGES):
                write_log(1, "Summary Updated")
                sum_mod = summary_service()
                
                old_messages = self.conversation[:self.THRESHOLD]
                new_summary = await sum_mod.summarize(self.summary, old_messages, chat_id)

                self.summary = new_summary

                self.conversation = self.conversation[self.THRESHOLD:]
        finally:
            self.summary_running = False
        
    def build_context(self):
        messages = []

        if self.summary:
            messages.append({
                "role" : "system",
                "content" : f"Conversation Summary :{self.summary}"
            })
        
        messages.extend(self.get_conversation())

        return messages