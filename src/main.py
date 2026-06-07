from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from .routes.index import index

load_dotenv()

app = FastAPI()

#Global Exception Handler
@app.exception_handler(Exception)
def global_exception_handler(req : Request, exe : Exception):
    return JSONResponse(
        status_code=500,
        content={
            "status" : False,
            "message" : str(exe)
        }
    )

app.include_router(
    index,
    prefix="/api"
)