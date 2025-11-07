from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """应用配置"""

    # 基础配置
    APP_NAME: str = "PDF to Markdown Converter"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"

    # CORS配置
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]

    # 文件配置
    UPLOAD_DIR: Path = Path(__file__).parent.parent.parent / "uploads"
    OUTPUT_DIR: Path = Path(__file__).parent.parent.parent / "outputs"
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: set = {".pdf"}

    # 转换器配置
    DEFAULT_CONVERTER: str = "pymupdf"
    AVAILABLE_CONVERTERS: list = ["pymupdf", "pdfplumber", "pypdf"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

# 确保目录存在
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
