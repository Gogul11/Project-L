from .model_service import model_service
from .summarize_service import summary_service
from .log_service import write_log

class chat_memory_service:
    conversation = []
    MAX_MESSAGES = 20
    THRESHOLD = 10
    summary = ""

    def __init__(self, msg_len):
        self.MAX_MESSAGES = msg_len
        self.THRESHOLD = msg_len // 2

    def add_user_message(self, msg):
        self.conversation.append({
            "role" : "user",
            "content" : msg
        })
    
    def add_assistant_message(self, msg):
        self.conversation.append({
            "role" : "assistant",
            "content" : msg
        })

    def get_conversation(self):
        return self.conversation[-self.MAX_MESSAGES:]
    
    def update_summary_if_needed(self):
        if(len(self.conversation) > self.MAX_MESSAGES):
            write_log(1, "Summary Updated")
            sum_mod = summary_service()
            
            old_messages = self.conversation[:self.THRESHOLD]
            new_summary = sum_mod.summarize(self.summary, old_messages)

            self.summary = new_summary

            self.conversation = self.conversation[self.THRESHOLD:]
        
    def build_context(self):
        messages = []

        if self.summary:
            messages.append({
                "role" : "system",
                "content" : f"Conversation Summary :{self.summary}"
            })
        
        messages.extend(self.get_conversation())

        return messages