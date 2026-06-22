from fastapi import APIRouter, Request, UploadFile, File, Form
from fastapi.responses import JSONResponse

from ..controllers.model_controller import modelController
from ..log_service import write_log
from ..controllers.chat_controller import *
from ..services.speech_service import speech_to_text

chat_router = APIRouter()

@chat_router.post("/reply")
async def chat(request : Request):
    write_log(1, "/api/chat/reply route called")

    body = await request.json()
    query = body.get("query")
    chat_id = body.get("chat_id")

    response = await modelController(query, chat_id)

    return JSONResponse(
        status_code=200,
        content={
            "status" : True,
            "message" : response
        }
    )

@chat_router.post("/audio-reply")
async def audio(
    file : UploadFile = File(...),
    chat_id : int = Form(...)
):
    write_log(1, "/api/chat/audio-reply route called")
    audio_bytes = await file.read()

    query = await speech_to_text(audio_bytes)

    response = await modelController(query, chat_id)

    return JSONResponse(
        status_code=200,
        content={
            "status" : True,
            "message" : response,
            "query" : query
        }
    )

@chat_router.post("/create_chat")
async def create_chat():
    response = await create_chat_controller()

    return JSONResponse(
        status_code=200,
        content=response
    )

@chat_router.get("/get_all_chats")
async def get_all_chat():
    response = await get_all_chat_controller()

    return JSONResponse(
        status_code=200,
        content=response
    )

@chat_router.get("/get_chat_message/{chat_id}")
async def get_chat_message(chat_id : int):
    response = await get_message(chat_id)

    return JSONResponse(
        status_code=200,
        content=response
    )