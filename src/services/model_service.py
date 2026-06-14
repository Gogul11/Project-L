import requests
import os
from dotenv import load_dotenv
import httpx

load_dotenv()
OLLAMA_CHAT_URL = os.getenv("OLLAMA_CHAT_URL")
OLLAMA_GEN_URL = os.getenv("OLLAMA_GEN_URL")

class model_service:

    async def chat(self, chats):
        async with httpx.AsyncClient(timeout=None) as client:
            response = await client.post(
                OLLAMA_CHAT_URL,
                json={
                    "model" : "qwen-local:latest",
                    "messages" : chats,
                    "stream" : False
                }
            )

            return response
    
    async def genreate(self, prompt):
        async with httpx.AsyncClient(timeout=None) as client:
            response = await client.post(
                OLLAMA_GEN_URL,
                json={
                    "model" : "qwen-local:latest",
                    "prompt" : prompt,
                    "stream" : False
                }
            )

            return response