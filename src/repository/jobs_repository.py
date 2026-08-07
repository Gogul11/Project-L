import json

from ..services.db.db_service import conn

class JOBRepository:
    async def add_job(self, job_type, run_at, payload):

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO jobs(type, run_at, payload)
            VALUES (?, ?, ?)
            """,
            (
                job_type,
                run_at,
                json.dumps(payload)
            )
        )

        conn.commit()