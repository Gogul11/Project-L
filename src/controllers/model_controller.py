import requests
import os
from dotenv import load_dotenv
import asyncio
import json
import inspect
import time
from datetime import datetime
from langchain.messages import ToolMessage, AIMessage

from ..services.memory_service import chat_memory_service
from ..services.model_service import model_service
from ..log_service import write_log
from .chat_controller import load_chat
from ..services.tool_service import TOOLS, TOOL_MAP

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL")

# conv_obj = chat_memory_service(12)
active_chats = {}
current_chat_id = -1
model = model_service(tools=TOOLS)

async def get_chat_memory(chat_id):

    if chat_id in active_chats:
        write_log(1, f"chat {chat_id} reloaded")
        return active_chats[chat_id]
    
    memory = await load_chat(chat_id)
    active_chats[chat_id] = memory

    return memory


async def modelController(prompt : str, chat_id : int):


    current_chat_id = chat_id
    print("Entry ", time.time())
    conv_obj = await get_chat_memory(chat_id)

    await conv_obj.add_user_message(prompt, chat_id)

    write_log(1, f"chat Id : {chat_id} \n Prompt : {prompt}")


    context = await conv_obj.build_context()
    write_log(1, f"Current Context : {context}")

    while True:

        print("Model Call ", time.time())


        response = await model.chat(context)
        
        print("Model Finish ", time.time())
        write_log(1, f"Response : {response}")

        message = response.content

        context.append(AIMessage(message))

        if not response.tool_calls:
            break
        if len(response.tool_calls) == 0:
            break   

        for tool_call in response.tool_calls:

            tool = TOOL_MAP[tool_call["name"]]
            result = await tool.ainvoke(tool_call["args"])
            
            write_log(1, f"Tool Result : {result}")

            context.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                ))


    await conv_obj.add_assistant_message(response.content, chat_id)
    asyncio.create_task(
        conv_obj.update_summary_if_needed(chat_id)
    ) 

    return response.content