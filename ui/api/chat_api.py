import httpx

from logger import write_log

api = "http://localhost:8000"

async def chat_api_call(input : str, chat_id : int):
    write_log(0, "Chat API Called " + input + " Chat Id " + chat_id)
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            response = await client.post(
                f'{api}/api/chat/reply',
                json={
                    "query" : input,
                    "chat_id" : chat_id
                }
            )

            write_log(0, "Response " + response.json())
            return response.json()
    except Exception as e:
        write_log(0, "Error at chat_api_call : \n" + e)
        return None
    
async def get_all_chat():
    try:
        async with httpx.AsyncClient(timeout=None) as client:
            res = await client.get(f"{api}/api/chat/get_all_chats")

            return res.json()["chats"]
    except Exception as e:
        write_log(0, "Error at get_all_chat : \n" + e)
        return None
    
async def create_new_chat():
    try:
        async with httpx.AsyncClient(timeout=None) as cli:
            res = await cli.post(f"{api}/api/chat/create_chat")

            return res.json()
    except Exception as e:
        write_log(0, "Error at create_new_chat : \n" + e)
        return None
    
async def get_chat_message(chat_id):
    try:
        async with httpx.AsyncClient(timeout=None) as cli:
            res = await cli.get(f"{api}/api/chat/get_chat_message/{chat_id}")
            return res.json()
    
    except Exception as e:
        write_log(0, "Error at get_chat_message : \n" + e)
        return None