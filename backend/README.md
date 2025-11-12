# PDF to Markdown Backend

FastAPI后端服务，提供PDF转Markdown的API接口。

## 功能特性

- RESTful API设计
- 支持多种PDF转换器（策略模式）
- 文件上传管理
- 批量处理支持
- 自动API文档（Swagger UI）
- CORS支持

## 技术栈

- FastAPI - 高性能Web框架
- Pydantic - 数据验证
- PyMuPDF (fitz) - PDF处理
- PDFPlumber - 表格提取
- PyPDF - 轻量级PDF处理
- Uvicorn - ASGI服务器

## 安装

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

## 运行

### 开发模式

```bash
# 方式1：使用Python
python -m app.main

# 方式2：使用uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 生产模式

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API文档

启动服务后访问：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 项目结构

```
backend/
├── app/
│   ├── api/                    # API路由
│   │   ├── endpoints/
│   │   │   ├── upload.py      # 文件上传端点
│   │   │   └── convert.py     # 转换端点
│   │   └── __init__.py
│   ├── converters/            # PDF转换器
│   │   ├── base.py           # 基类和工厂
│   │   ├── pymupdf_converter.py
│   │   ├── pdfplumber_converter.py
│   │   ├── pypdf_converter.py
│   │   └── __init__.py
│   ├── core/                  # 核心配置
│   │   ├── config.py         # 配置文件
│   │   └── __init__.py
│   ├── models/               # 数据模型
│   │   ├── schemas.py        # Pydantic模型
│   │   └── __init__.py
│   ├── utils/                # 工具函数
│   │   ├── file_handler.py   # 文件处理
│   │   └── __init__.py
│   └── main.py              # 应用入口
├── uploads/                  # 上传目录
├── outputs/                  # 输出目录
├── requirements.txt         # 依赖列表
├── Dockerfile              # Docker配置
└── README.md              # 文档
```

## 配置

在 `app/core/config.py` 中修改配置，或使用 `.env` 文件：

```env
APP_NAME=PDF to Markdown Converter
MAX_FILE_SIZE=52428800
CORS_ORIGINS=["http://localhost:3000"]
```

## 添加新转换器

1. 创建新的转换器类，继承 `PDFConverter`：

```python
# app/converters/my_converter.py
from pathlib import Path
from typing import Dict, Any
from .base import PDFConverter

class MyConverter(PDFConverter):
    def convert(self, pdf_path: Path) -> str:
        # 实现转换逻辑
        self.validate_pdf(pdf_path)
        # ... 转换代码
        return markdown_content

    def get_info(self) -> Dict[str, Any]:
        return {
            "name": "myconverter",
            "display_name": "My Converter",
            "description": "我的转换器描述",
            "features": ["特性1", "特性2", "特性3"]
        }
```

2. 在 `app/converters/__init__.py` 中注册：

```python
from .my_converter import MyConverter

def register_converters():
    ConverterFactory.register("pymupdf", PyMuPDFConverter())
    ConverterFactory.register("pdfplumber", PDFPlumberConverter())
    ConverterFactory.register("pypdf", PyPDFConverter())
    ConverterFactory.register("myconverter", MyConverter())  # 添加新转换器
```

## 测试

```bash
# 运行测试（需要先安装pytest）
pip install pytest pytest-cov
pytest

# 带覆盖率
pytest --cov=app tests/
```

## 部署

### 使用Docker

```bash
# 构建镜像
docker build -t pdf2md-backend .

# 运行容器
docker run -d -p 8000:8000 --name pdf2md-backend pdf2md-backend
```

### 使用Gunicorn

```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

## 故障排除

### 常见问题

1. **导入错误**
   - 确保在backend目录下运行
   - 检查Python路径配置

2. **依赖安装失败**
   - 尝试升级pip: `pip install --upgrade pip`
   - 使用国内镜像: `pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt`

3. **端口被占用**
   - 更改端口: `uvicorn app.main:app --port 8001`
   - 或终止占用进程

## 性能优化

- 使用多worker: `--workers 4`
- 启用文件缓存
- 定期清理临时文件
- 使用CDN加速文件下载

## 安全建议

- 限制上传文件大小
- 验证文件类型
- 使用HTTPS
- 实现请求频率限制
- 定期更新依赖
