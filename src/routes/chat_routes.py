from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from ..controllers.chat_controller import modelController

chat_router = APIRouter()

@chat_router.post("/reply")
async def chat(request : Request):
    body = await request.json()
    query = body.get("query")

    response = await modelController(query)
    print("Query : ", query)
    print("----------------")
    print("Reply : ", response)

    return JSONResponse(
        status_code=200,
        content={
            "status" : True,
            "message" : response
        }
    )

