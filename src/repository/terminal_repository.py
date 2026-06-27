import uuid
import subprocess
from collections import OrderedDict

class TerminalManager:
    sessions = OrderedDict()

    def __init__(self):
        pass

    def _run(self, cmd):
        return subprocess.run(
            cmd,
            text=True,
            stderr=subprocess.PIPE
        )
    
    def create_session(self, session_name=None):
        # session_id = str(uuid.uuid4())[:8]
        if session_name == None or session_name == "":
            return {
                "Error" : "Session name must needed to create a tmux session"
            }
        result = self._run(["tmux", "new-session", "-d", "-s", session_name])

        if result.returncode != 0:
            raise Exception(result.stderr)
        
        TerminalManager.sessions[session_name] = {
            "session_name" : session_name
        }

        TerminalManager.sessions.move_to_end(session_name)

        return {
            "session_name" : session_name
        }
    
    @classmethod
    def get_active_session(cls):
        if not TerminalManager.sessions:
            return None
        
        return next(reversed(TerminalManager.sessions))
    
    def clear_active_session(self, session_name=None):
        if session_name == None or session_name == "":
            return {
                "Error" : "Session name must needed to clear a tmux session"
            }
        self._run(["tmux", "send-keys", "-t", session_name, "exit", "Enter"])
        self._run(["tmux", "kill-session", "-t", session_name])
        
        del TerminalManager.sessions[session_name]

        return {
            "message" : "session cleared successfully"
        }
    
    def mark_active(self, session_name):
        if session_name not in TerminalManager.sessions:
            raise Exception("Session does not exist")

        TerminalManager.sessions.move_to_end(session_name)

    @classmethod
    def list_sessions(cls):
        active = cls.get_active_session()

        return [
            f"{name}{' (active)' if name == active else ''}"
            for name in TerminalManager.sessions
        ]