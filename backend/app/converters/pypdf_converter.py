from pypdf import PdfReader
from pathlib import Path
from typing import Dict, Any
from .base import PDFConverter


class PyPDFConverter(PDFConverter):
    """基于PyPDF的转换器 - 轻量级纯文本提取"""

    def convert(self, pdf_path: Path) -> str:
        """使用PyPDF转换PDF为Markdown"""
        self.validate_pdf(pdf_path)

        markdown_content = []
        markdown_content.append(f"# {pdf_path.stem}\n")

        try:
            reader = PdfReader(str(pdf_path))

            # 添加PDF元数据
            if reader.metadata:
                markdown_content.append("\n## Document Information\n")
                if reader.metadata.title:
                    markdown_content.append(f"**Title:** {reader.metadata.title}\n")
                if reader.metadata.author:
                    markdown_content.append(f"**Author:** {reader.metadata.author}\n")
                if reader.metadata.subject:
                    markdown_content.append(f"**Subject:** {reader.metadata.subject}\n")
                markdown_content.append(f"**Pages:** {len(reader.pages)}\n")

            # 提取每页内容
            for page_num, page in enumerate(reader.pages, 1):
                markdown_content.append(f"\n## Page {page_num}\n")

                text = page.extract_text()
                if text:
                    # 清理和格式化文本
                    lines = text.split('\n')
                    for line in lines:
                        line = line.strip()
                        if line:
                            markdown_content.append(f"{line}\n")

            return "\n".join(markdown_content)

        except Exception as e:
            raise RuntimeError(f"PyPDF转换失败: {str(e)}")

    def get_info(self) -> Dict[str, Any]:
        """获取转换器信息"""
        return {
            "name": "pypdf",
            "display_name": "PyPDF",
            "description": "轻量级转换器，适合简单文本提取",
            "features": [
                "轻量级",
                "无外部依赖",
                "提取元数据",
                "适合纯文本PDF"
            ]
        }
