from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 初始化FastAPI应用
app = FastAPI(
    title="RoundTalk - 圆桌会议AI模拟器",
    version="1.0.0",
    description="基于OpenAI的跨学科名人AI对话模拟器"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Vite开发服务器
        "http://localhost:5173",  # 备用Vite端口
        "http://127.0.0.1:3000",
        "http://frontend:3000",   # Docker容器
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """API根路径"""
    return {
        "message": "欢迎使用RoundTalk圆桌会议AI模拟器",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/api/health")
async def health_check():
    """健康检查端点"""
    openai_key = os.getenv("OPENAI_API_KEY")
    return {
        "status": "healthy",
        "service": "roundtalk-backend",
        "openai_configured": bool(openai_key)
    }


# TODO: 添加圆桌讨论路由
# from routers import roundtable
# app.include_router(roundtable.router, prefix="/api/v1/roundtable", tags=["roundtable"])


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )