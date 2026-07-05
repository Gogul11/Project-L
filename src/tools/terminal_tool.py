import subprocess

from ..repository.terminal_repository import TerminalManager

term = TerminalManager()

def open_terminal(session_name=None):
    if session_name == None or session_name == "":
        return {
            "Error" : "Session name must needed to open a terminal"
        }

    res = term.create_session(session_name)

    subprocess.Popen([
        "gnome-terminal", "--", "tmux", "attach", "-t", session_name
    ])

    return{
        "status" : f"opened a terminal",
        "res" : res
    }

def run_command(command, session_name=None):
    if(session_name==None or session_name == ''):
        session_name = term.get_active_session()
        print(session_name)
    
    term._run(["tmux", "send-keys", "-t", session_name, command, "Enter"])
    term.mark_active(session_name)

    return {
        "status" : f"Executed command : {command}, session : {session_name}, Command successfully executed"
    }

def clear_terminal(session_name=None):
    if(session_name==None or session_name == ''):
        session_name = term.get_active_session()

    res = term.clear_active_session(session_name)

    return res