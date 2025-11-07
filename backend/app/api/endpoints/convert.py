from fastapi import APIRouter, HTTPException, status
from fastapi.responses import FileResponse
from typing import List

from app.core.config import settings
from app.models.schemas import (
    ConversionRequest,
    BatchConversionRequest,
    ConversionResult,
    BatchConversionResponse,
    ConversionStatus,
    ConverterInfo
)
from app.converters import ConverterFactory
from app.utils.file_handler import get_file_path, save_markdown

router = APIRouter()


@router.post("/convert", response_model=ConversionResult)
async def convert_pdf(request: ConversionRequest):
    """
    转换单个PDF文件为Markdown

    - **file_id**: 文件ID（上传时返回）
    - **converter**: 转换器类型（pymupdf, pdfplumber, pypdf）
    """
    try:
        # 获取PDF文件路径
        pdf_path = get_file_path(request.file_id, settings.UPLOAD_DIR)

        # 获取转换器
        converter = ConverterFactory.get_converter(request.converter)

        # 执行转换
        markdown_content = converter.convert(pdf_path)

        # 保存Markdown文件
        save_markdown(request.file_id, markdown_content, settings.OUTPUT_DIR)

        return ConversionResult(
            file_id=request.file_id,
            filename=pdf_path.name,
            status=ConversionStatus.COMPLETED,
            markdown_content=markdown_content,
            converter_used=request.converter
        )

    except FileNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        return ConversionResult(
            file_id=request.file_id,
            filename="",
            status=ConversionStatus.FAILED,
            error=str(e),
            converter_used=request.converter
        )


@router.post("/convert-batch", response_model=BatchConversionResponse)
async def convert_batch(request: BatchConversionRequest):
    """
    批量转换PDF文件为Markdown

    - **file_ids**: 文件ID列表
    - **converter**: 转换器类型
    """
    results = []
    succeeded = 0
    failed = 0

    for file_id in request.file_ids:
        try:
            # 获取PDF文件路径
            pdf_path = get_file_path(file_id, settings.UPLOAD_DIR)

            # 获取转换器
            converter = ConverterFactory.get_converter(request.converter)

            # 执行转换
            markdown_content = converter.convert(pdf_path)

            # 保存Markdown文件
            save_markdown(file_id, markdown_content, settings.OUTPUT_DIR)

            results.append(ConversionResult(
                file_id=file_id,
                filename=pdf_path.name,
                status=ConversionStatus.COMPLETED,
                markdown_content=markdown_content,
                converter_used=request.converter
            ))
            succeeded += 1

        except Exception as e:
            results.append(ConversionResult(
                file_id=file_id,
                filename="",
                status=ConversionStatus.FAILED,
                error=str(e),
                converter_used=request.converter
            ))
            failed += 1

    return BatchConversionResponse(
        total=len(request.file_ids),
        succeeded=succeeded,
        failed=failed,
        results=results
    )


@router.get("/download/{file_id}")
async def download_markdown(file_id: str):
    """
    下载转换后的Markdown文件

    - **file_id**: 文件ID
    """
    try:
        markdown_path = settings.OUTPUT_DIR / f"{file_id}.md"

        if not markdown_path.exists():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Markdown文件不存在"
            )

        return FileResponse(
            path=markdown_path,
            filename=f"{file_id}.md",
            media_type="text/markdown"
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/converters", response_model=List[ConverterInfo])
async def list_converters():
    """获取所有可用的转换器信息"""
    converters = ConverterFactory.get_all_converters()
    return [converter.get_info() for converter in converters.values()]
