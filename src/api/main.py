"""
FastAPI 백엔드 서버
OpenAI API를 안전하게 관리하고 프론트엔드에 서비스 제공
"""

import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv
import openai

# 환경 변수 로드
load_dotenv()

# OpenAI API 키 설정
openai.api_key = os.getenv("OPENAI_API_KEY")

# FastAPI 앱 생성
app = FastAPI(
    title="OpenAI API Management",
    description="OpenAI API를 관리하는 웹 애플리케이션",
    version="1.0.0"
)

# CORS 설정
origins = os.getenv("CORS_ORIGINS", "http://localhost:8000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 정적 파일 제공 (프론트엔드)
app.mount("/static", StaticFiles(directory="src/web/static"), name="static")


# Pydantic 모델
class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = "gpt-3.5-turbo"
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 500


class ChatResponse(BaseModel):
    response: str
    usage: dict


class CompletionRequest(BaseModel):
    prompt: str
    model: Optional[str] = "gpt-3.5-turbo-instruct"
    max_tokens: Optional[int] = 100
    temperature: Optional[float] = 0.7


# API 엔드포인트

@app.get("/", response_class=HTMLResponse)
async def root():
    """메인 페이지"""
    try:
        with open("src/web/index.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return HTMLResponse(
            content="<h1>웹 페이지를 찾을 수 없습니다</h1>",
            status_code=404
        )


@app.get("/api/health")
async def health_check():
    """서버 상태 확인"""
    api_key_status = "설정됨" if openai.api_key else "미설정"
    return {
        "status": "healthy",
        "api_key_status": api_key_status,
        "message": "서버가 정상적으로 작동 중입니다"
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    채팅 완료 API
    OpenAI의 Chat Completion API를 사용합니다
    """
    if not openai.api_key:
        raise HTTPException(
            status_code=500,
            detail="OpenAI API 키가 설정되지 않았습니다. .env 파일을 확인하세요."
        )

    try:
        # OpenAI API 호출
        response = openai.chat.completions.create(
            model=request.model,
            messages=[
                {"role": "user", "content": request.message}
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        return ChatResponse(
            response=response.choices[0].message.content,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"OpenAI API 오류: {str(e)}"
        )


@app.post("/api/completion")
async def completion(request: CompletionRequest):
    """
    텍스트 완료 API
    OpenAI의 Completion API를 사용합니다
    """
    if not openai.api_key:
        raise HTTPException(
            status_code=500,
            detail="OpenAI API 키가 설정되지 않았습니다. .env 파일을 확인하세요."
        )

    try:
        response = openai.completions.create(
            model=request.model,
            prompt=request.prompt,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        return {
            "completion": response.choices[0].text,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"OpenAI API 오류: {str(e)}"
        )


@app.get("/api/models")
async def list_models():
    """사용 가능한 OpenAI 모델 목록"""
    if not openai.api_key:
        raise HTTPException(
            status_code=500,
            detail="OpenAI API 키가 설정되지 않았습니다."
        )

    try:
        models = openai.models.list()
        return {
            "models": [model.id for model in models.data]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"모델 목록을 가져오는 중 오류: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))

    print(f"🚀 서버 시작: http://{host}:{port}")
    print(f"📚 API 문서: http://{host}:{port}/docs")

    uvicorn.run(app, host=host, port=port)
