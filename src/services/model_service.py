import requests
import os
from dotenv import load_dotenv
import httpx
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

load_dotenv()
OLLAMA_CHAT_URL = os.getenv("OLLAMA_CHAT_URL")
OLLAMA_GEN_URL = os.getenv("OLLAMA_GEN_URL")
OLLAMA_MODEL_NAME = os.getenv("OLLAMA_MODEL_NAME")

class model_service:
    def __init__(self, tools=None):
        llm = ChatOllama(
            model = OLLAMA_MODEL_NAME,
            temperature=0
        )

        self.model = llm.bind_tools(tools) if tools else llm

    async def chat(self, chats):
        response = await self.model.ainvoke(chats)

        return response

    async def generate(self, prompt):
        response = await self.model.ainvoke([
            HumanMessage(content=prompt)
        ])

        return response