from fastapi import APIRouter, UploadFile, File, HTTPException, status
from typing import List
from pathlib import Path

from app.core.config import settings
from app.models.schemas import FileUploadResponse
from app.utils.file_handler import save_uploaded_file, validate_file_size

router = APIRouter()


@router.post("/upload", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    """
    上传单个PDF文件

    - **file**: PDF文件
    """
    # 验证文件类型
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只支持PDF文件"
        )

    # 读取文件内容
    content = await file.read()

    # 验证文件大小
    if not validate_file_size(len(content), settings.MAX_FILE_SIZE):
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"文件大小超过限制 ({settings.MAX_FILE_SIZE / 1024 / 1024}MB)"
        )

    try:
        # 保存文件
        file_id, saved_path = save_uploaded_file(
            content,
            file.filename,
            settings.UPLOAD_DIR
        )

        return FileUploadResponse(
            file_id=file_id,
            filename=file.filename,
            size=len(content),
            message="文件上传成功"
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"文件保存失败: {str(e)}"
        )


@router.post("/upload-batch", response_model=List[FileUploadResponse])
async def upload_batch(files: List[UploadFile] = File(...)):
    """
    批量上传PDF文件

    - **files**: 多个PDF文件
    """
    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="未提供文件"
        )

    if len(files) > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="单次最多上传10个文件"
        )

    results = []
    errors = []

    for file in files:
        try:
            # 验证文件类型
            if not file.filename.lower().endswith('.pdf'):
                errors.append(f"{file.filename}: 不是PDF文件")
                continue

            # 读取文件内容
            content = await file.read()

            # 验证文件大小
            if not validate_file_size(len(content), settings.MAX_FILE_SIZE):
                errors.append(f"{file.filename}: 文件过大")
                continue

            # 保存文件
            file_id, saved_path = save_uploaded_file(
                content,
                file.filename,
                settings.UPLOAD_DIR
            )

            results.append(FileUploadResponse(
                file_id=file_id,
                filename=file.filename,
                size=len(content),
                message="上传成功"
            ))

        except Exception as e:
            errors.append(f"{file.filename}: {str(e)}")

    # 如果有错误，在响应中包含错误信息
    if errors and not results:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"errors": errors, "message": "所有文件上传失败"}
        )

    return results
