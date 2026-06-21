from ..services.db.db_service import conn

class Chat_repository:

    #Create a new Chat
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
    
    #Add chat message
    async def add_chat_message(self, conv, chat_id):
        role = conv["role"]
        message = conv["content"]
        cursor = conn.cursor()

        cursor.execute(
            """
                INSERT INTO MESSAGES (message, chat_id, role)
                VALUES(?, ?, ?)
            """,
            (message, chat_id, role)
        )

        conn.commit()

    #Get all chat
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
    
    #Get Chat message
    async def get_messages(self, chat_id):
        cursor = conn.cursor()

        cursor.execute(
            """
                SELECT * FROM  messages where chat_id = (?)
        """,(chat_id,))

        messages = cursor.fetchall()

        conn.commit()

        return messages