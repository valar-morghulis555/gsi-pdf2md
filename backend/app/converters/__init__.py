from .base import PDFConverter, ConverterFactory
from .pymupdf_converter import PyMuPDFConverter
from .pdfplumber_converter import PDFPlumberConverter
from .pypdf_converter import PyPDFConverter


# 注册所有转换器
def register_converters():
    """注册所有可用的转换器"""
    ConverterFactory.register("pymupdf", PyMuPDFConverter())
    ConverterFactory.register("pdfplumber", PDFPlumberConverter())
    ConverterFactory.register("pypdf", PyPDFConverter())


# 自动注册
register_converters()

__all__ = [
    "PDFConverter",
    "ConverterFactory",
    "PyMuPDFConverter",
    "PDFPlumberConverter",
    "PyPDFConverter",
]
