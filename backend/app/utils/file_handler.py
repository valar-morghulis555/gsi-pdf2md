import hashlib
import shutil
from pathlib import Path
from typing import Tuple
from datetime import datetime


def generate_file_id(filename: str) -> str:
    """生成唯一文件ID"""
    timestamp = datetime.now().isoformat()
    unique_string = f"{filename}_{timestamp}"
    return hashlib.md5(unique_string.encode()).hexdigest()


def save_uploaded_file(file_content: bytes, filename: str, upload_dir: Path) -> Tuple[str, Path]:
    """
    保存上传的文件

    Args:
        file_content: 文件内容
        filename: 原始文件名
        upload_dir: 上传目录

    Returns:
        (file_id, saved_path) 元组
    """
    file_id = generate_file_id(filename)
    file_extension = Path(filename).suffix

    # 创建保存路径
    saved_filename = f"{file_id}{file_extension}"
    saved_path = upload_dir / saved_filename

    # 保存文件
    with open(saved_path, "wb") as f:
        f.write(file_content)

    return file_id, saved_path


def get_file_path(file_id: str, directory: Path) -> Path:
    """根据文件ID获取文件路径"""
    # 查找匹配的文件
    for file_path in directory.glob(f"{file_id}.*"):
        return file_path

    raise FileNotFoundError(f"未找到文件ID: {file_id}")


def save_markdown(file_id: str, markdown_content: str, output_dir: Path) -> Path:
    """
    保存Markdown内容

    Args:
        file_id: 文件ID
        markdown_content: Markdown内容
        output_dir: 输出目录

    Returns:
        保存的文件路径
    """
    output_filename = f"{file_id}.md"
    output_path = output_dir / output_filename

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown_content)

    return output_path


def cleanup_old_files(directory: Path, max_age_hours: int = 24):
    """清理旧文件"""
    current_time = datetime.now().timestamp()
    max_age_seconds = max_age_hours * 3600

    for file_path in directory.iterdir():
        if file_path.is_file():
            file_age = current_time - file_path.stat().st_mtime
            if file_age > max_age_seconds:
                file_path.unlink()


def validate_file_size(file_size: int, max_size: int) -> bool:
    """验证文件大小"""
    return file_size <= max_size
