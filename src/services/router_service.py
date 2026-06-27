from ..repository.terminal_repository import TerminalManager

class router_service:

  def build_prompt(self, prompt):
      terminal_sessions = TerminalManager.list_sessions()
      return f"""
  Route the user's request to a tool.

  Tools:
  - get_time: current time.
  - get_summary(chat_id): summarize another chat by ID only.
  - list_chats: list chats and conversations(only).
  - open_terminal(session_name): open gnome terminal with session name Extract a reasonable session name.
  - run_command(command, session_name) : use only to run a command in specified terminal or terminal session , DO NOT create a terminal session
  - clear_terminal(session_name) : use when user has intent to exit the terminal or terminal session
 
  Tool rules:
    For terminal related tools : 
      An active terminal already exists unless told otherwise.

      If a command needs to be executed, ALWAYS use run_command.

      Call open_terminal ONLY if the user explicitly asks to:
      - create a new terminal
      - open another terminal
      - start a new terminal

      Do not open a terminal simply because a command is being executed.

  Data:
   - Existing terminal sessions: {', '.join(terminal_sessions) if terminal_sessions else 'None'}
  
  Rules:
- Return ONLY a JSON array.
- Each item:
  {{
    "tool": "...",
    "args": {{}}
  }}
- Multiple tools -> multiple objects.
- No tool needed:
  [
    {{"tool":"none"}}
  ]
- No explanations.
- No markdown.

  Output:
  [
    {{
      "tool": "<tool name>",
      "args": {{}}
    }}
  ]

  If no tool:
  [
    {{"tool":"none"}}
  ]

  User:
  {prompt}
  """
      