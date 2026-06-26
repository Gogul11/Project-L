class router_service:
    GET_TIME_PROMPT = """
1. get_time

Use when user query has similar intent like:
- current time
- what time is it
- tell me the time

Examples:

Current time
[
  {"tool":"get_time"}
]

What time is it?
[
  {"tool":"get_time"}
]
"""
    
    GET_SUMMARY_PROMPT = f"""
2. get_summary

  Use ONLY when the user explicitly refers to ANOTHER chat.

  Valid examples:
  - summarize chat 5
  - summary of chat 3
  - what did we discuss in chat 2
  - get summary of chat 10

  For get_summary:
  - Extract chat_id from the query.
  - chat_id must be greater than 0.

  DO NOT USE get_summary for:
  - summarize this chat
  - summarize current chat
  - summarize our conversation
  - what did we discuss
  - summary of this conversation
  - summary of current conversation
  - summary of this chat

These refer to the CURRENT conversation and require NO TOOL.

Examples:

Summary of chat 1
[
  {{"tool":"get_summary","args":{{"chat_id":1}}}}
]

Summary of chat 1 and chat 5
[
  {{"tool":"get_summary","args":{{"chat_id":1}}}},
  {{"tool":"get_summary","args":{{"chat_id":5}}}}
]
"""
    
    LIST_CHATS_PROMPT = f"""
3. list_chats
   Use when user wants to see available chats.

   Examples:
   - show my chats
   - list chats
   - show all chats
   - what chats do I have
   - display chat history
   - show conversation list
   - list all conversations

Example Output:

List chats:
[
  {{"tool":"list_chats","args":{{}}}}
]

Show all conversations:
[
  {{"tool":"list_chats","args":{{}}}}
]
"""
    
    NEW_TERMINAL_SESSION_PROMPT = f"""
4. new_terminal_session

  Use when the user wants to CREATE a new terminal session.

  Examples:
  - create a terminal session
  - create a new terminal session
  - start a terminal session named ai-session
  - create terminal session called backend
  - make a new tmux session

  For new_terminal_session:
  - session_name is must.
  - If the user provides a name, extract it.
  - If no name is provided, do not use the tool.

Examples:

create a terminal session named ai-session

  [
    {{"tool":"new_terminal_session","args":{{"session_name":"ai-session"}}}}
  ]

create a terminal session

  [
    {{"tool":"new_terminal_session","args":{{}}}}
  ]
"""

    OPEN_TERMINAL_PROMPT = f"""
5. open_terminal

  Use when the user wants to OPEN a visible terminal window attached to an existing session.

  Examples:
  - open terminal ai-session
  - open the terminal for backend
  - launch terminal for session dev
  - show terminal ai-session
  - attach to session ai-session

  For open_terminal:
  - A session_name is REQUIRED.
  - Only use this tool when the user specifies which session to open.
  - If no session name is provided, do NOT call the tool.

Examples:

open terminal ai-session

  [
    {{"tool":"open_terminal","args":{{"session_name":"ai-session"}}}}
  ]

show terminal backend

  [
    {{"tool":"open_terminal","args":{{"session_name":"backend"}}}}
  ]
open a terminal
  [
    {{"tool":"open_terminal","args":{{}}}}
  ]
"""

    ROUTER_RULES = f"""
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

"""
    
    def build_prompt(self, prompt):
      return f"""
  You are a tool router.

  {self.GET_TIME_PROMPT}

  {self.GET_SUMMARY_PROMPT}

  {self.LIST_CHATS_PROMPT}

  {self.NEW_TERMINAL_SESSION_PROMPT}

  {self.OPEN_TERMINAL_PROMPT}

  {self.ROUTER_RULES}

  No tool needed:
  [
    {{"tool":"none"}}
  ]

  User Query:
  {prompt}
"""
      