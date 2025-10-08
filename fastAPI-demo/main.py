from importlib import reload
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator, model_validator
import threading, os
import time, asyncio
from typing import Dict, Any
from openai import OpenAI, AsyncClient
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Thread Info API",
    description="API endpoints demonstrating thread information and blocking IO",
    docs_url="/docs" if os.getenv("DEBUG") == "True" else None,
    redoc_url="/redoc" if os.getenv("DEBUG") == "True" else None,
    openapi_url="/openapi.json" if os.getenv("DEBUG") == "True" else None,
)

global thread_id
thread_id = 0

class ThreadInfo(BaseModel):
    thread_id: int
    thread_name: str
    is_alive: bool
    is_daemon: bool
    native_id: int
    message: str
    thread_id_new: int

    @field_validator("thread_id_new", mode="before")
    def thread_id_new(cls, v):
        return v + 1

    @field_validator("thread_id_new", mode="after")
    def thread_id_new(cls, v):
        return v + 1

@app.get("/api/thread-info-1")
async def get_thread_info_1():
    """First endpoint demonstrating thread info and blocking IO"""
    print("first request started")
    current_thread = threading.current_thread()
    
    # Simulate blocking IO
    await asyncio.sleep(5)
    global thread_id
    thread_id += 1    
    data = {
        'thread_id': current_thread.ident,
        'thread_name': current_thread.name,
        'is_alive': current_thread.is_alive(),
        'is_daemon': current_thread.daemon,
        'native_id': getattr(current_thread, 'native_id', None) or 0,
        'message': 'This is the first API endpoint with blocking IO',
        'thread_id_new': thread_id
    }

    # client = OpenAI(
    #     base_url="https://openrouter.ai/api/v1",
    #     api_key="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",
    # )

    # response = client.chat.completions.create(
    #     model="tngtech/deepseek-r1t2-chimera:free",
    #     messages=[
    #         {"role": "system", "content": "You are an expert Python code reviewer."},
    #         {"role": "user", "content": "Write an essay on the topic of 'The Importance of Education' in 5000 words."}
    #     ],
    #     temperature=0.2,
    #     # stream=True
    #     # max_tokens=min(2000, self.max_tokens)
    # )
    
    # # Extract the JSON response
    # content = response.choices[0].message.content
    print("first request Thread ID: ", thread_id)

    # print("first request Thread ID: ", thread_id)

    return data
    
    # return {
    #     **data, "content": content
    # }

@app.get("/api/thread-info-2", response_model=ThreadInfo)
async def get_thread_info_2():
    """Second endpoint demonstrating thread info and blocking IO"""
    print("second request started")
    current_thread = threading.current_thread()
    
    # Simulate a different blocking IO duration
    # time.sleep(5)
    global thread_id
    thread_id += 2
    data = {
        'thread_id': current_thread.ident,
        'thread_name': current_thread.name,
        'is_alive': current_thread.is_alive(),
        'is_daemon': current_thread.daemon,
        'native_id': getattr(current_thread, 'native_id', None) or 0,
        'message': 'This is the second API endpoint with blocking IO',
        'thread_id_new': thread_id
    }
    print("second request Thread ID: ", thread_id)
    
    return data


async def new_task():
    print("Background Thread started")
    current_thread = threading.current_thread()
    # time.sleep(10)
    # await asyncio.sleep(10)
    global thread_id
    thread_id += 10
    print("Background Thread ID: ", current_thread.ident)

@app.get("/api/thread-info-3", response_model=ThreadInfo)
async def get_thread_info_3(background: BackgroundTasks):
    """Third endpoint demonstrating thread info and blocking IO"""
    print("third request started")
    current_thread = threading.current_thread()
    
    # Simulate a different blocking IO duration
    # time.sleep(2)
    global thread_id
    thread_id += 3
    data = {
        'thread_id': current_thread.ident,
        'thread_name': current_thread.name,
        'is_alive': current_thread.is_alive(),
        'is_daemon': current_thread.daemon,
        'native_id': getattr(current_thread, 'native_id', None) or 0,
        'message': 'This is the second API endpoint with blocking IO',
        'thread_id_new': thread_id
    }

    background.add_task(new_task)
    print("third request Thread ID: ", current_thread.ident)
    
    return data

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)