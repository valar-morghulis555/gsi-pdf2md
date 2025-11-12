# PDF to Markdown Frontend

基于React + TypeScript + Vite构建的现代化前端应用。

## 功能特性

- 拖拽上传PDF文件
- 批量文件处理
- 多种转换器选择
- 实时转换状态
- Markdown预览
- 文件下载
- 响应式设计

## 技术栈

- React 18 - UI框架
- TypeScript - 类型安全
- Vite - 构建工具
- Axios - HTTP客户端
- CSS3 - 样式

## 快速开始

### 安装依赖

```bash
npm install
```

### 开发模式

```bash
npm run dev
```

应用将运行在 http://localhost:3000

### 构建生产版本

```bash
npm run build
```

构建产物在 `dist/` 目录

### 预览生产构建

```bash
npm run preview
```

## 项目结构

```
frontend/
├── public/              # 静态资源
├── src/
│   ├── api/            # API客户端
│   │   └── client.ts   # Axios封装
│   ├── components/     # React组件
│   │   ├── FileUpload.tsx         # 文件上传
│   │   ├── ConverterSelect.tsx    # 转换器选择
│   │   └── ResultDisplay.tsx      # 结果显示
│   ├── types/          # TypeScript类型
│   │   └── index.ts
│   ├── App.tsx         # 主应用
│   ├── App.css         # 样式
│   └── main.tsx        # 入口文件
├── index.html          # HTML模板
├── package.json        # 依赖配置
├── tsconfig.json       # TypeScript配置
├── vite.config.ts      # Vite配置
├── Dockerfile          # Docker配置
└── README.md          # 文档
```

## 配置

### API代理配置

在 `vite.config.ts` 中配置后端API代理：

```typescript
export default defineConfig({
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      }
    }
  }
})
```

### 环境变量

创建 `.env.local` 文件：

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## 组件说明

### FileUpload

文件上传组件，支持：
- 点击上传
- 拖拽上传
- 多文件上传
- 文件类型验证

```tsx
<FileUpload
  onFilesSelected={handleFilesSelected}
  uploading={uploading}
/>
```

### ConverterSelect

转换器选择组件，支持：
- 显示所有可用转换器
- 转换器详细信息
- 选择高亮

```tsx
<ConverterSelect
  selectedConverter={selectedConverter}
  onConverterChange={setSelectedConverter}
/>
```

### ResultDisplay

结果展示组件，支持：
- 文件列表显示
- 转换状态
- 下载功能
- 文件移除

```tsx
<ResultDisplay
  files={files}
  results={results}
  onRemoveFile={handleRemoveFile}
/>
```

## 样式定制

在 `App.css` 中修改样式变量：

```css
/* 主题颜色 */
.app {
  --primary-color: #667eea;
  --secondary-color: #764ba2;
  --success-color: #28a745;
  --danger-color: #dc3545;
}
```

## 开发指南

### 添加新功能

1. 创建新组件在 `src/components/`
2. 定义类型在 `src/types/`
3. 添加API方法在 `src/api/client.ts`
4. 在 `App.tsx` 中集成

### 代码规范

```bash
# 运行lint
npm run lint

# 自动修复
npm run lint -- --fix
```

## 部署

### 静态部署

构建后将 `dist/` 目录部署到任何静态服务器：

- Netlify
- Vercel
- GitHub Pages
- AWS S3
- Nginx

### Nginx配置

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /path/to/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://backend:8000;
    }
}
```

### Docker部署

```bash
# 构建镜像
docker build -t pdf2md-frontend .

# 运行容器
docker run -d -p 3000:80 pdf2md-frontend
```

## 浏览器支持

- Chrome (最新)
- Firefox (最新)
- Safari (最新)
- Edge (最新)

## 性能优化

- 代码分割
- 懒加载
- Tree shaking
- Gzip压缩
- CDN加速

## 故障排除

### 开发服务器启动失败

```bash
# 清除缓存
rm -rf node_modules
npm install

# 或使用yarn
yarn install
```

### 构建失败

```bash
# 检查TypeScript错误
npm run type-check

# 清除构建缓存
rm -rf dist
npm run build
```

### API请求失败

检查：
1. 后端服务是否运行
2. 代理配置是否正确
3. CORS设置是否正确
4. 网络连接

## 贡献指南

1. Fork项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 许可证

MIT License
