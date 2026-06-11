import requests
import os
from dotenv import load_dotenv

load_dotenv()
OLLAMA_CHAT_URL = os.getenv("OLLAMA_CHAT_URL")
OLLAMA_GEN_URL = os.getenv("OLLAMA_GEN_URL")

class model_service:

    def chat(self, chats):
        response = requests.post(
            OLLAMA_CHAT_URL,
            json={
                "model" : "qwen-local:latest",
                "messages" : chats,
                "stream" : False
            }
        )

        return response
    
    def genreate(self, prompt):
        response = requests.post(
            OLLAMA_GEN_URL,
            json={
                "model" : "qwen-local:latest",
                "prompt" : prompt,
                "stream" : False
            }
        )

        return response