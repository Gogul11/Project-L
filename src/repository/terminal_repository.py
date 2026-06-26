import uuid
import subprocess

class TerminalManager:
    def __init__(self):
        self.sessions = {}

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
        
        self.sessions[session_name] = {
            "session_name" : session_name
        }

        return {
            "session_name" : session_name
        }