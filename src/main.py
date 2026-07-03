from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from datetime import date
from fastapi.middleware.cors import CORSMiddleware

from .routes.index import index
from .log_service import write_log

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,  # Must be False when using "*"
    allow_methods=["*"],
    allow_headers=["*"]
)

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

write_log(1, f"Backend Logs : {date.today()}")

app.include_router(
    index,
    prefix="/api"
)