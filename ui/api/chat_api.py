import httpx

from logger import write_log

api = "http://localhost:8000"

async def chat_api_call(prompt : str, chat_id : int):
    write_log(0, f"Chat API Called {prompt}  Chat Id : {chat_id}")
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            response = await client.post(
                f'{api}/api/chat/reply',
                json={
                    "query" : prompt,
                    "chat_id" : chat_id
                }
            )

            write_log(0, f"Response {response.json()}")
            return response.json()
    except Exception as e:
        write_log(0, f"Error at chat_api_call : \n {e}")
        return None
    
async def audio_api_call(files, chat_id):
    write_log(0, f"Audio API Called Chat Id : {chat_id}")
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            data = {"chat_id" : chat_id}
            response = await client.post(f"{api}/api/chat/audio-reply", files = files, data = data)

            write_log(0, f"Response {response.json()}")
            return response.json()
        
    except Exception as e:
        write_log(0, f"Error at chat_api_call : \n {e}")
        return None
    
    
async def get_all_chat():
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            res = await client.get(f"{api}/api/chat/get_all_chats")

            return res.json()["chats"]
    except Exception as e:
        write_log(0, f"Error at chat_api_call : \n {e}")
        return None
    
async def create_new_chat():
    try:
        async with httpx.AsyncClient(timeout=None) as cli:
            res = await cli.post(f"{api}/api/chat/create_chat")

            return res.json()
    except Exception as e:
        write_log(0, f"Error at chat_api_call : \n {e}")
        return None
    
async def get_chat_message(chat_id):
    try:
        async with httpx.AsyncClient(timeout=None) as cli:
            res = await cli.get(f"{api}/api/chat/get_chat_message/{chat_id}")
            return res.json()
    
    except Exception as e:
        write_log(0, f"Error at chat_api_call : \n {e}")
        return None