import subprocess

from ..repository.terminal_repository import TerminalManager

def new_terminal_session(**args):
    term = TerminalManager()

    return term.create_session(**args)

def open_terminal(session_name=None):
    if session_name == None or session_name == "":
        return {
            "Error" : "Session name must needed to open a terminal"
        }
    
    subprocess.Popen([
        "gnome-terminal", "--", "tmux", "attach", "-t", session_name
    ])

    return{
        "status" : "opened"
    }