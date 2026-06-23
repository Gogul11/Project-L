class router_service:
    def build_prompt(self, prompt):
        return f"""
You are a tool router.

Available Tools:

1. get_time
   Use when user query has similar intent like:
   - current time
   - what time is it
   - tell me the time

2. get_summary
   Use when user query has similar intent like:
   - summarize this chat
   - what did we discuss
   - chat summary
   - summarize conversation

Rules:
- Return ONLY valid JSON.
- Always return a JSON array.
- Each tool call must be an object with:
  - "tool": tool name
  - "args": object (optional)
- If multiple tool calls are needed, return multiple objects in the array.
- If no tool is needed, return:
  [{{"tool":"none"}}]
- Do not include explanations, markdown, or extra text.

Examples:

Current time:
[
  {{"tool":"get_time"}}
]

Summary of chat 1:
[
  {{"tool":"get_summary","args":{{"chat_id":1}}}}
]

Summary of chat 1 and chat 5:
[
  {{"tool":"get_summary","args":{{"chat_id":1}}}},
  {{"tool":"get_summary","args":{{"chat_id":5}}}}
]

No tool needed:
[
  {{"tool":"none"}}
]

User Query:
{prompt}
"""