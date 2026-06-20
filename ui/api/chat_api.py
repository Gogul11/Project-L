import httpx
def chat_api_call(input : str):
    print(input)
    with httpx.AsyncClient(timeout=None) as client:
        response = client.post(
            'http://localhost:8000/api/chat/reply',
            json={
                "query" : input
            }
        )

        print(response)

        return response.json()