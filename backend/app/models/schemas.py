from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum


class ConverterType(str, Enum):
    """转换器类型枚举"""
    PYMUPDF = "pymupdf"
    PDFPLUMBER = "pdfplumber"
    PYPDF = "pypdf"


class ConversionStatus(str, Enum):
    """转换状态枚举"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class FileUploadResponse(BaseModel):
    """文件上传响应"""
    file_id: str
    filename: str
    size: int
    message: str


class ConversionRequest(BaseModel):
    """转换请求"""
    file_id: str
    converter: ConverterType = Field(default=ConverterType.PYMUPDF, description="转换器类型")


class BatchConversionRequest(BaseModel):
    """批量转换请求"""
    file_ids: List[str]
    converter: ConverterType = Field(default=ConverterType.PYMUPDF, description="转换器类型")


class ConversionResult(BaseModel):
    """单个转换结果"""
    file_id: str
    filename: str
    status: ConversionStatus
    markdown_content: Optional[str] = None
    error: Optional[str] = None
    converter_used: str


class BatchConversionResponse(BaseModel):
    """批量转换响应"""
    total: int
    succeeded: int
    failed: int
    results: List[ConversionResult]


class ConverterInfo(BaseModel):
    """转换器信息"""
    name: str
    display_name: str
    description: str
    features: List[str]


class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    version: str
    available_converters: List[str]
