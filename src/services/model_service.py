import requests
import os
from dotenv import load_dotenv
import httpx

load_dotenv()
OLLAMA_CHAT_URL = os.getenv("OLLAMA_CHAT_URL")
OLLAMA_GEN_URL = os.getenv("OLLAMA_GEN_URL")

class model_service:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=None) 
    async def chat(self, chats, tools=None):
        payload = {
            "model" : "qwen-local:latest",
            "messages" : chats,
            "stream" : False
        }

        if tools:
            payload["tools"] = tools
        response = await self.client.post(
            OLLAMA_CHAT_URL,
            json=payload
        )

        return response
    
    async def genreate(self, prompt):
        
        response = await self.client.post(
            OLLAMA_GEN_URL,
            json={
                "model" : "qwen-local:latest",
                "prompt" : prompt,
                "stream" : False
            }
        )

        return response
    