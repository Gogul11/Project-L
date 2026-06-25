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
                INSERT INTO MESSAGES (content, chat_id, role)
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
    
    #update chat Summary
    async def update_chat_summary(self, summary, chat_id):
        cursor = conn.cursor()

        cursor.execute(
            """
                INSERT INTO chat_summaries (chat_id, summary) VALUES (?, ?)
                ON CONFLICT (chat_id) DO UPDATE SET
                 summary = excluded.summary;
            """,
            (chat_id, summary,)
        )
        conn.commit()
    
    #Get the recent chat summary
    async def get_chat_summary(self, chat_id):
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT summary
            FROM chat_summaries
            WHERE chat_id = ?
            """,
            (chat_id,)
        )

        row = cursor.fetchone()

        return row[0] if row else ""
    
    #get recent 10 messages
    async def get_recent_messages(self, chat_id, limit=20):
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT role, content
            FROM messages
            WHERE chat_id = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (chat_id, limit)
        )

        rows = cursor.fetchall()

        messages = [
            {
                "role": row[0],
                "content": row[1]
            }
            for row in reversed(rows)
        ]

        return messages
    
    async def update_chat_title(self, title : str, chat_id : int):
        cursor = conn.cursor()
    
        cursor.execute("""
        UPDATE chats SET title = ? where chat_id = ? 
        """
        , (title, chat_id))

        conn.commit()

        return True
    
    async def get_chat_title(self, chat_id : int):
        cursor = conn.cursor()

        cursor.execute("SELECT title from chats where chat_id = ?", (chat_id,))
        
        old_title = cursor.fetchone()[0]

        return old_title
    
    async def list_chats(self):
        cursor = conn.cursor()

        cursor.execute("""SELECT * FROM chats""")

        chats = cursor.fetchall()

        return chats