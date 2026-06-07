from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from .chat_routes import chat_router

index = APIRouter()

@index.get("/test")
def test(req : Request):
    try:
        return JSONResponse(
            status_code=200,
            content={
                "status" : True,
                "message" : "Welcome to ProjectLugog"
            }
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "Message" : str(e)
            }
        )

index.include_router(
    chat_router,
    prefix="/chat"
)