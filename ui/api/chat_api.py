import httpx
api = "http://localhost:8000"

async def chat_api_call(input : str, chat_id : int):
    print(input, chat_id)
    async with httpx.AsyncClient(timeout=None) as client:
        response = await client.post(
            f'{api}/api/chat/reply',
            json={
                "query" : input,
                "chat_id" : chat_id
            }
        )

        print(response)

        return response.json()

async def get_all_chat():
    async with httpx.AsyncClient(timeout=None) as client:
        res = await client.get(f"{api}/api/chat/get_all_chats")

        return res.json()["chats"]

async def create_new_chat():
    async with httpx.AsyncClient(timeout=None) as cli:
        res = await cli.post(f"{api}/api/chat/create_chat")

        return res.json()

async def get_chat_message(chat_id):
    try:
        async with httpx.AsyncClient(timeout=None) as cli:
            res = await cli.get(f"{api}/api/chat/get_chat_message/{chat_id}")
            print(res.json())
            return res.json()
    
    except Exception as e:
        print("Error ", e)
        return None