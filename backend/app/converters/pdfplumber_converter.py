import pdfplumber
from pathlib import Path
from typing import Dict, Any
from .base import PDFConverter


class PDFPlumberConverter(PDFConverter):
    """基于PDFPlumber的转换器 - 擅长提取表格和布局"""

    def convert(self, pdf_path: Path) -> str:
        """使用PDFPlumber转换PDF为Markdown"""
        self.validate_pdf(pdf_path)

        markdown_content = []
        markdown_content.append(f"# {pdf_path.stem}\n")

        try:
            with pdfplumber.open(str(pdf_path)) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    markdown_content.append(f"\n## Page {page_num}\n")

                    # 提取文本
                    text = page.extract_text()
                    if text:
                        markdown_content.append(text)
                        markdown_content.append("\n")

                    # 提取表格
                    tables = page.extract_tables()
                    if tables:
                        markdown_content.append("\n### Tables\n")
                        for table_num, table in enumerate(tables, 1):
                            markdown_content.append(f"\n**Table {table_num}:**\n")
                            markdown_content.append(self._format_table_as_markdown(table))
                            markdown_content.append("\n")

            return "\n".join(markdown_content)

        except Exception as e:
            raise RuntimeError(f"PDFPlumber转换失败: {str(e)}")

    def _format_table_as_markdown(self, table: list) -> str:
        """将表格格式化为Markdown表格"""
        if not table or not table[0]:
            return ""

        # 创建表格标题
        headers = [str(cell) if cell else "" for cell in table[0]]
        md_table = [" | ".join(headers)]

        # 添加分隔符
        md_table.append(" | ".join(["---"] * len(headers)))

        # 添加数据行
        for row in table[1:]:
            cells = [str(cell) if cell else "" for cell in row]
            md_table.append(" | ".join(cells))

        return "\n".join(md_table)

    def get_info(self) -> Dict[str, Any]:
        """获取转换器信息"""
        return {
            "name": "pdfplumber",
            "display_name": "PDFPlumber",
            "description": "擅长提取表格和保留布局的转换器",
            "features": [
                "表格提取优秀",
                "保留布局信息",
                "精确的文本定位",
                "适合结构化文档"
            ]
        }
