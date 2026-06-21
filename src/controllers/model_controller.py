import requests
import os
from dotenv import load_dotenv
import asyncio

from ..services.memory_service import chat_memory_service
from ..services.model_service import model_service
from ..log_service import write_log

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL")

conv_obj = chat_memory_service(12)

async def modelController(prompt : str, chat_id : int):

    # response = requests.post(
    #     OLLAMA_URL,
    #     json={
    #         "model" : "qwen-local:latest",
    #         "prompt" : prompt,
    #         "stream" : False
    #     }
    # )
    write_log(1, f"chat Id : {chat_id} \n Prompt : {prompt}")

    conv_obj.add_user_message(prompt, chat_id)
    # conv_obj.update_summary_if_needed()

    context = conv_obj.build_context()
    write_log(1, f"Current Context : {context}")

    model = model_service()

    response = await model.chat(context)
    write_log(1, f"Response : {response.json()}")

    data = response.json()

    conv_obj.add_assistant_message(data["message"]["content"], chat_id)
    asyncio.create_task(
        conv_obj.update_summary_if_needed()
    ) 

    return data["message"]["content"]