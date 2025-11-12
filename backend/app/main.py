from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.api import api_router
from app.models.schemas import HealthResponse

# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="一个支持多种转换方式的PDF转Markdown工具",
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用PDF转Markdown转换服务",
        "version": settings.VERSION,
        "docs": "/docs",
        "api": settings.API_PREFIX
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    from app.converters import ConverterFactory

    return HealthResponse(
        status="healthy",
        version=settings.VERSION,
        available_converters=ConverterFactory.list_converters()
    )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理"""
    return JSONResponse(
        status_code=500,
        content={
            "detail": "服务器内部错误",
            "error": str(exc)
        }
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
