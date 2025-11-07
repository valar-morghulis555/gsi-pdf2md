# GSI PDF to Markdown Converter

一个功能强大的PDF转Markdown工具，支持多种转换方式和批量处理。

## 功能特性

- ✅ **前后端分离架构**：React前端 + FastAPI后端
- ✅ **多种转换器**：支持PyMuPDF、PDFPlumber、PyPDF三种转换方式
- ✅ **批量上传**：一次可上传多个PDF文件
- ✅ **批量转换**：支持批量转换处理
- ✅ **拖拽上传**：支持拖拽文件上传
- ✅ **转换器对比**：每个转换器有详细的功能说明，便于选择
- ✅ **下载功能**：转换完成后可直接下载Markdown文件
- ✅ **实时状态**：显示每个文件的转换状态
- ✅ **美观界面**：现代化的渐变设计UI

## 技术栈

### 后端
- Python 3.8+
- FastAPI - 高性能Web框架
- PyMuPDF - PDF处理库
- PDFPlumber - 表格提取专家
- PyPDF - 轻量级PDF库
- Uvicorn - ASGI服务器

### 前端
- React 18
- TypeScript
- Vite - 快速构建工具
- Axios - HTTP客户端

## 项目结构

```
gsi-pdf2md/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── converters/     # PDF转换器实现
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   └── utils/          # 工具函数
│   ├── uploads/            # 上传文件目录
│   ├── outputs/            # 输出文件目录
│   └── requirements.txt    # Python依赖
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── api/          # API客户端
│   │   └── types/        # TypeScript类型
│   └── package.json      # Node依赖
└── README.md            # 项目文档
```

## 快速开始

### 方式一：使用Docker Compose（推荐）

```bash
# 启动所有服务
docker-compose up -d

# 访问应用
# 前端: http://localhost:3000
# 后端API文档: http://localhost:8000/docs
```

### 方式二：手动启动

#### 1. 启动后端

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 启动服务
python -m app.main
# 或
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将运行在 `http://localhost:8000`

#### 2. 启动前端

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端应用将运行在 `http://localhost:3000`

## 使用指南

### 1. 上传PDF文件

- 点击上传区域选择文件
- 或直接拖拽PDF文件到上传区域
- 支持一次上传多个文件（最多10个）
- 单个文件最大50MB

### 2. 选择转换器

**PyMuPDF**
- 速度快，文本提取准确
- 支持复杂PDF
- 适合一般用途

**PDFPlumber**
- 表格提取优秀
- 保留布局信息
- 适合包含表格的文档

**PyPDF**
- 轻量级
- 提取元数据
- 适合简单文本PDF

### 3. 转换和下载

- 点击"转换"按钮开始批量转换
- 等待转换完成
- 点击"下载MD"按钮下载Markdown文件

## API文档

启动后端服务后，访问以下地址查看详细API文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 主要API端点

#### 文件上传
- `POST /api/v1/files/upload` - 上传单个文件
- `POST /api/v1/files/upload-batch` - 批量上传文件

#### PDF转换
- `POST /api/v1/convert/convert` - 转换单个文件
- `POST /api/v1/convert/convert-batch` - 批量转换
- `GET /api/v1/convert/download/{file_id}` - 下载Markdown
- `GET /api/v1/convert/converters` - 获取转换器列表

## 配置选项

### 后端配置

在 `backend/app/core/config.py` 中可以修改：

- `MAX_FILE_SIZE`: 最大文件大小（默认50MB）
- `UPLOAD_DIR`: 上传目录
- `OUTPUT_DIR`: 输出目录
- `CORS_ORIGINS`: CORS允许的域名

### 前端配置

在 `frontend/vite.config.ts` 中可以修改：

- `server.port`: 前端端口（默认3000）
- `server.proxy`: 后端代理配置

## 开发指南

### 添加新的转换器

1. 在 `backend/app/converters/` 创建新的转换器类
2. 继承 `PDFConverter` 基类
3. 实现 `convert()` 和 `get_info()` 方法
4. 在 `backend/app/converters/__init__.py` 中注册

示例：

```python
from .base import PDFConverter

class MyConverter(PDFConverter):
    def convert(self, pdf_path: Path) -> str:
        # 实现转换逻辑
        pass

    def get_info(self) -> Dict[str, Any]:
        return {
            "name": "myconverter",
            "display_name": "My Converter",
            "description": "我的转换器",
            "features": ["特性1", "特性2"]
        }

# 在__init__.py中注册
ConverterFactory.register("myconverter", MyConverter())
```

## 生产部署

### 环境变量

创建 `.env` 文件：

```env
# 后端配置
APP_NAME=PDF to Markdown Converter
MAX_FILE_SIZE=52428800
CORS_ORIGINS=["http://localhost:3000","https://your-domain.com"]

# 生产环境
ENVIRONMENT=production
```

### Docker部署

```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### Nginx配置示例

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # 前端
    location / {
        proxy_pass http://localhost:3000;
    }

    # 后端API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 故障排除

### 常见问题

1. **上传失败**
   - 检查文件大小是否超过限制
   - 确认文件是PDF格式

2. **转换失败**
   - 尝试使用不同的转换器
   - 检查PDF文件是否损坏
   - 查看后端日志获取详细错误

3. **CORS错误**
   - 检查后端配置中的CORS_ORIGINS
   - 确认前端和后端URL正确

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 联系方式

如有问题或建议，请提交Issue。
