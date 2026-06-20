from ..services.db.db_service import conn

class Chat_repository:

    def create_chat(self):
        cursor = conn.cursor()

        cursor.execute(
            """
                INSERT INTO chats (title)
                values (?)
            """,
            ('New L',)
        )

        conn.commit()

        return cursor.lastrowid
    
    async def add_chat_message(self, conv):
        role = conv["role"]
        message = conv["content"]
        chat_id = 1
        cursor = conn.cursor()

        cursor.execute(
            """
                INSERT INTO MESSAGES (message, chat_id, role)
                VALUES(?, ?, ?)
            """,
            (message, chat_id, role)
        )

        conn.commit()

    async def get_all_chat(self):
        cursor = conn.cursor()

        cursor.execute(
            """
                SELECT * FROM chats
            """
        )
        chats = cursor.fetchall()
        conn.commit()
        return chats