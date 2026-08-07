import requests
import os
from dotenv import load_dotenv
import asyncio
import json
import inspect
import time
from datetime import datetime

from ..services.memory_service import chat_memory_service
from ..services.model_service import model_service
from ..log_service import write_log
from .chat_controller import load_chat
from ..services.router_service import router_service
from ..services.tool_service import TOOLS,get_tool_schema

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL")

# conv_obj = chat_memory_service(12)
active_chats = {}
current_chat_id = -1
model = model_service()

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

    # conv_obj.update_summary_if_needed()

    context = await conv_obj.build_context()
    write_log(1, f"Current Context : {context}")

    while True:

        print("Model Call ", time.time())

        context.append({
            "role" : "time",
            "time" : datetime.now().isoformat()
        })
        response = await model.chat(context, tools=get_tool_schema())
        
        print("Model Finish ", time.time())
        write_log(1, f"Response : {response.json()}")

        data = response.json()
        message = data["message"]

        context.append(message)

        if "tool_calls" not in message:
            break

        for tool_call in message["tool_calls"]:
            function = tool_call["function"]

            tool_name = function["name"]
            args = function["arguments"]

            tool_fn = TOOLS[tool_name]["function"]

            if inspect.iscoroutinefunction(tool_fn):
                result = await tool_fn(**args)
            else:
                result = tool_fn(**args)
            
            write_log(1, f"Tool Result : {result}")

            context.append({
                "role": "tool",
                "name": tool_name,
                "content": str(result)
            })

        context.append({
            "role" : "time",
            "time" : datetime.now().isoformat()
        })
        response = await model.chat(
            context,
            tools=get_tool_schema()
        )

        data = response.json()


    await conv_obj.add_assistant_message(data["message"]["content"], chat_id)
    asyncio.create_task(
        conv_obj.update_summary_if_needed(chat_id)
    ) 

    return data["message"]["content"]