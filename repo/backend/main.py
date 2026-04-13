from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from routers import roundtable
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 初始化FastAPI应用
app = FastAPI(
    title="RoundTalk - 圆桌会议AI模拟器",
    version="1.0.0",
    description="基于OpenAI GPT的跨学科名人AI对话模拟器",
    openapi_url="/api/openapi.json"
)

# 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Vite开发服务器
        "http://localhost:5173",  # 备用Vite端口
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://frontend:3000",   # Docker容器内前端服务
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(
    roundtable.router, 
    prefix="/api/v1/roundtable", 
    tags=["roundtable"]
)


@app.get("/")
async def root():
    """API根路径"""
    return {
        "message": "欢迎使用RoundTalk圆桌会议AI模拟器",
        "version": "1.0.0",
        "description": "体验历史名人间的跨学科智慧对话",
        "docs": "/docs",
        "openapi": "/api/openapi.json"
    }


@app.get("/api/health")
async def health_check():
    """健康检查端点"""
    openai_key_configured = bool(os.getenv("OPENAI_API_KEY"))
    return {
        "status": "healthy",
        "service": "roundtalk-backend",
        "version": "1.0.0",
        "openai_configured": openai_key_configured,
        "dependencies": {
            "openai": "✅" if openai_key_configured else "❌ 未配置OPENAI_API_KEY"
        }
    }


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """HTTP异常处理器"""
    logger.error(f"HTTP {exc.status_code}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "type": "http_error",
            "status_code": exc.status_code
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """通用异常处理器"""
    logger.error(f"Unexpected error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "内部服务器错误",
            "type": "server_error",
            "status_code": 500
        }
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )