from .model_service import model_service
from ..log_service import write_log
from ..repository.chat_repository import Chat_repository
class summary_service:
    
    async def summarize(self, old_summary,messages, chat_id):
      text = ""

      for msg in messages:
         text += f"{msg['role']}: {msg['content']}\n"

      prompt = f"""
You are an expert conversation summarizer for a personal AI assistant.

Current Memory:
{old_summary}

Recent Conversation:
{text}

Your task is to analyze the conversation and produce a concise memory summary.

Focus on extracting:

1. User Goals
- Long-term objectives
- Ongoing tasks or projects
- Problems the user is trying to solve

2. User Interests
- Topics the user frequently discusses
- Technologies, hobbies, domains, or fields of interest

3. User Preferences
- Preferred tools, frameworks, workflows, communication styles, etc.

4. Recurring Topics
- Subjects appearing repeatedly across messages

5. Active Projects
- Current applications, systems, products, or initiatives the user is working on

Rules:
- Summarize, do not copy conversation messages.
- Do not include assistant responses unless they reveal user intent.
- Ignore one-off factual questions.
- Ignore definitions, explanations, and general knowledge requests.
- Ignore temporary details unless they are part of an ongoing project.
- Merge similar information into a single concise statement.
- Keep the memory compact and useful for future conversations.
- If no new long-term information is found, return the existing memory unchanged.

Output Format:

User Goals:
- ...

Active Projects:
- ...

Interests:
- ...

Preferences:
- ...

Recurring Topics:
- ...

Updated Memory Summary:
<final concise memory paragraph>
"""
      model = model_service()
      summary = await model.genreate(prompt)

      write_log(1, f"Summary Text : {text}")
      write_log(1, f"summary : {summary.json()['response']}")

      repo = Chat_repository()
      await repo.update_chat_summary(summary.json()['response'], chat_id)

      return summary.json()["response"]