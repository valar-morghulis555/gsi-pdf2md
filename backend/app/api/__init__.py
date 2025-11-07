from fastapi import APIRouter
from app.api.endpoints import upload, convert

api_router = APIRouter()

# 注册路由
api_router.include_router(upload.router, prefix="/files", tags=["文件上传"])
api_router.include_router(convert.router, prefix="/convert", tags=["PDF转换"])
