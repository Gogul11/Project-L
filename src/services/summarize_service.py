from .model_service import model_service
from .log_service import write_log

class summary_service:
    
    def summarize(self, old_summary,messages):
        text = ""

        for msg in messages:
            text += f"{msg['role']}: {msg['content']}\n"

        prompt = f"""
You are maintaining memory for a personal AI assistant.

Current Memory:
{old_summary}

Recent Conversation:
{text}

Update the memory.

Keep only:
- user preferences
- user goals
- user projects
- user habits
- personal information explicitly shared
- long-term context that will help future conversations

Do NOT store:
- general knowledge
- definitions
- explanations
- facts that can be looked up later
- temporary discussion details

Return concise memory only.
"""
        model = model_service()
        summary = model.genreate(prompt)
        write_log(1, f"Summary Text : {text}")
        write_log(1, f"summary : {summary.json()['response']}")

        return summary.json()["response"]