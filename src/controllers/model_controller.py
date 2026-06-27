import requests
import os
from dotenv import load_dotenv
import asyncio
import json
import inspect
import time

from ..services.memory_service import chat_memory_service
from ..services.model_service import model_service
from ..log_service import write_log
from .chat_controller import load_chat
from ..services.router_service import router_service
from ..services.tool_service import TOOLS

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

async def tool_call(prompt : str):
    write_log(1, f"Tool Call is called")
    router = router_service()
    prompt = router.build_prompt(prompt)
    print("Tool call ", time.time())
    response = await model.genreate(prompt)
    print("Tool finish", time.time())
    write_log(1, f"Tool model call response : {response.json()["response"]}")

    decision = json.loads(response.json()["response"])

    tools_used = []

    for d in decision:
        tool_name = d["tool"]

        if tool_name == "none":
            return None
        
        if tool_name not in TOOLS:
            write_log(1, f"Unknown tool: {tool_name}")
            continue
        
        tool_fn = TOOLS[tool_name]

        args = d.get("args", {})

        if inspect.iscoroutinefunction(tool_fn):
            result = await tool_fn(**args)
        else:
            result = tool_fn(**args)
        
        write_log(1, f"Tool response Tool name : {tool_name}, response : {result}")

        tools_used.append({
                "tool" : tool_name,
                "result" : result
            })
    
    return tools_used if tools_used else None

async def modelController(prompt : str, chat_id : int):

    # response = requests.post(
    #     OLLAMA_URL,
    #     json={
    #         "model" : "qwen-local:latest",
    #         "prompt" : prompt,
    #         "stream" : False
    #     }
    # )
    current_chat_id = chat_id
    print("Entry ", time.time())
    conv_obj = await get_chat_memory(chat_id)

    conv_obj.add_user_message(prompt, chat_id)

    tool_result = await tool_call(prompt)

    if tool_result:
        tool_message = {
            "role": "system",
            "content": f"Tool result: {tool_result}"
        }
        conv_obj.conversation.append(tool_message)

    write_log(1, f"chat Id : {chat_id} \n Prompt : {prompt}")

    # conv_obj.update_summary_if_needed()

    context = conv_obj.build_context()
    write_log(1, f"Current Context : {context}")

    print("Model Call ", time.time())
    response = await model.chat(context)
    print("Model Finish ", time.time())
    write_log(1, f"Response : {response.json()}")

    data = response.json()

    conv_obj.add_assistant_message(data["message"]["content"], chat_id)
    asyncio.create_task(
        conv_obj.update_summary_if_needed(chat_id)
    ) 

    return data["message"]["content"]