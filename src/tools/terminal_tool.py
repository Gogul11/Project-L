import subprocess
from langchain.tools import tool

from ..repository.terminal_repository import TerminalManager

term = TerminalManager()


@tool
def open_terminal(session_name: str | None = None):
    """Open a terminal attached to the specified tmux session."""

    if not session_name:
        return {
            "error": "A session name is required to open a terminal."
        }

    res = term.create_session(session_name)

    subprocess.Popen([
        "gnome-terminal",
        "--",
        "tmux",
        "attach",
        "-t",
        session_name,
    ])

    return {
        "status": "Opened terminal.",
        "result": res,
    }


@tool
def run_command(command: str, session_name: str | None = None):
    """Run a command in the specified tmux session."""

    if not session_name:
        session_name = term.get_active_session()

    if not session_name:
        return {
            "error": "No active session found."
        }

    term._run([
        "tmux",
        "send-keys",
        "-t",
        session_name,
        command,
        "Enter",
    ])

    term.mark_active(session_name)

    return {
        "status": "Command executed successfully.",
        "command": command,
        "session_name": session_name,
    }


@tool
def clear_terminal(session_name: str | None = None):
    """Clear the specified tmux session."""

    if not session_name:
        session_name = term.get_active_session()

    if not session_name:
        return {
            "error": "No active session found."
        }

    return term.clear_active_session(session_name)