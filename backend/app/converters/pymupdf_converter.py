import fitz  # PyMuPDF
from pathlib import Path
from typing import Dict, Any
from .base import PDFConverter


class PyMuPDFConverter(PDFConverter):
    """基于PyMuPDF的转换器 - 快速且支持格式化文本"""

    def convert(self, pdf_path: Path) -> str:
        """使用PyMuPDF转换PDF为Markdown"""
        self.validate_pdf(pdf_path)

        markdown_content = []
        markdown_content.append(f"# {pdf_path.stem}\n")

        try:
            doc = fitz.open(str(pdf_path))

            for page_num in range(len(doc)):
                page = doc[page_num]

                # 添加页码标记
                markdown_content.append(f"\n## Page {page_num + 1}\n")

                # 提取文本
                text = page.get_text("text")

                # 基本格式化
                lines = text.split('\n')
                for line in lines:
                    line = line.strip()
                    if line:
                        # 尝试识别标题（全大写或较短的行）
                        if len(line) < 100 and (line.isupper() or len(line.split()) < 8):
                            markdown_content.append(f"\n### {line}\n")
                        else:
                            markdown_content.append(f"{line}\n")

            doc.close()

            return "\n".join(markdown_content)

        except Exception as e:
            raise RuntimeError(f"PyMuPDF转换失败: {str(e)}")

    def get_info(self) -> Dict[str, Any]:
        """获取转换器信息"""
        return {
            "name": "pymupdf",
            "display_name": "PyMuPDF",
            "description": "快速的PDF转换器，支持基本格式化",
            "features": [
                "速度快",
                "文本提取准确",
                "支持复杂PDF",
                "保留基本格式"
            ]
        }
