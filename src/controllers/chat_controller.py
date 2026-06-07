import requests
import os
from dotenv import load_dotenv

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL")

async def modelController(prompt : str):

    # response = requests.post(
    #     OLLAMA_URL,
    #     json={
    #         "model" : "qwen-local:latest",
    #         "prompt" : prompt,
    #         "stream" : False
    #     }
    # )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model" : "qwen-local:latest",
            "messages" : [
                {
                    "role" : "user",
                    "content" : prompt
                }
            ],
            "stream" : False
        }
    )

    data = response.json()
    return data["message"]["content"]