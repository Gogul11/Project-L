from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from ..controllers.chat_controller import modelController
from ..services.log_service import write_log

chat_router = APIRouter()

@chat_router.post("/reply")
async def chat(request : Request):
    write_log(1, "/api/chat/reply route called")

    body = await request.json()
    query = body.get("query")

    response = await modelController(query)

    return JSONResponse(
        status_code=200,
        content={
            "status" : True,
            "message" : response
        }
    )

