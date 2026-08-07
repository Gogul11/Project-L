import datetime

from ..repository.jobs_repository import JOBRepository


jobrepo = JOBRepository()

async def create_reminder(chat_id, message, remind_at):
    datetime.fromisoformat(remind_at)

    await jobrepo.add_job(
        "reminder",
        remind_at,
        {
            "chat_id": chat_id,
            "message": message
        }
    )

    return {
        "success": True,
        "message": f"Reminder scheduled for {remind_at}"
    }