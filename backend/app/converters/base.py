from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any


class PDFConverter(ABC):
    """PDF转换器基类（策略模式）"""

    def __init__(self):
        self.name = self.__class__.__name__

    @abstractmethod
    def convert(self, pdf_path: Path) -> str:
        """
        将PDF转换为Markdown

        Args:
            pdf_path: PDF文件路径

        Returns:
            转换后的Markdown文本
        """
        pass

    @abstractmethod
    def get_info(self) -> Dict[str, Any]:
        """
        获取转换器信息

        Returns:
            包含转换器名称、描述和特性的字典
        """
        pass

    def validate_pdf(self, pdf_path: Path) -> bool:
        """验证PDF文件是否有效"""
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF文件不存在: {pdf_path}")
        if not pdf_path.suffix.lower() == '.pdf':
            raise ValueError(f"文件不是PDF格式: {pdf_path}")
        return True


class ConverterFactory:
    """转换器工厂类"""

    _converters: Dict[str, PDFConverter] = {}

    @classmethod
    def register(cls, name: str, converter: PDFConverter):
        """注册转换器"""
        cls._converters[name] = converter

    @classmethod
    def get_converter(cls, name: str) -> PDFConverter:
        """获取转换器实例"""
        converter = cls._converters.get(name)
        if not converter:
            raise ValueError(f"未找到转换器: {name}")
        return converter

    @classmethod
    def get_all_converters(cls) -> Dict[str, PDFConverter]:
        """获取所有已注册的转换器"""
        return cls._converters.copy()

    @classmethod
    def list_converters(cls) -> list:
        """列出所有可用的转换器名称"""
        return list(cls._converters.keys())
