# Anti-Refactoring Generator

生成"反重构"代码（故意违反最佳实践），用于教育和反模式检测。

## 功能

- 将合法代码转换为反模式代码
- 支持多种反模式：魔法数字、God Class、Long Method、Empty Catch、Duplicate Code
- 提供代码高亮和导出功能
- 用户认证和历史记录
- RESTful API 接口

## 安装

### 前置要求

- Python 3.8+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

依赖列表：
- fastapi==0.104.1
- uvicorn==0.24.0
- jinja2==3.1.2
- python-multipart==0.0.6
- pydantic==2.5.0
- PyJWT==2.8.0
- esprima==4.0.1

## 运行

### 开发模式

```bash
python main.py
```

服务将在 http://localhost:8000 启动。

### 生产模式

使用 uvicorn 运行：

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 使用 Docker（可选）

```bash
# 构建镜像
docker build -t anti-refactoring-generator .

# 运行容器
docker run -p 8000:8000 anti-refactoring-generator
```

## 使用示例

### Web 界面

1. 访问 http://localhost:8000
2. 注册用户账号
3. 输入代码到代码编辑器
4. 选择要生成的反模式类型
5. 点击"生成反模式代码"
6. 查看生成的反模式代码
7. 可选：导出代码为 .py 文件

### API 使用示例

#### 1. 用户注册

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=secret123"
```

#### 2. 用户登录

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=secret123"
```

响应：
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "username": "testuser"
}
```

#### 3. 生成魔法数字反模式代码

```bash
curl -X GET "http://localhost:8000/api/generate/magic-number?code=def calculate():%0A%20%20x%20%3D%201%0A%20%20y%20%3D%202%0A%20%20return%20x%20%2B%20y" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### 4. 获取所有反模式规则

```bash
curl -X GET "http://localhost:8000/api/patterns"
```

#### 5. 导出代码

```bash
curl -X GET "http://localhost:8000/api/export/magic-number?code=..." \
  -H "Authorization: Bearer YOUR_TOKEN" \
  --output anti_pattern.py
```

#### 6. 查看历史记录

```bash
curl -X GET "http://localhost:8000/api/history" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## API 文档

启动服务后，访问以下地址查看完整的 API 文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 主要 API 端点

#### 认证相关

- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

#### 代码解析

- `GET /api/parse` - 解析 Python 代码
- `GET /api/parse-js` - 解析 JavaScript 代码

#### 反模式生成

- `GET /api/generate/magic-number` - 生成魔法数字反模式
- `GET /api/generate/god-class` - 生成 God Class 反模式
- `GET /api/generate/long-method` - 生成 Long Method 反模式
- `GET /api/generate/empty-catch` - 生成 Empty Catch 反模式
- `GET /api/generate/duplicate-code` - 生成 Duplicate Code 反模式

#### 导出功能

- `GET /api/export/magic-number` - 导出魔法数字反模式代码
- `GET /api/export/god-class` - 导出 God Class 反模式代码
- `GET /api/export/long-method` - 导出 Long Method 反模式代码
- `GET /api/export/empty-catch` - 导出 Empty Catch 反模式代码
- `GET /api/export/duplicate-code` - 导出 Duplicate Code 反模式代码

#### 历史记录

- `GET /api/history` - 获取历史记录
- `POST /api/history` - 保存历史记录
- `DELETE /api/history/{record_id}` - 删除历史记录
- `POST /api/history/clear` - 清空历史记录

#### 反模式文档

- `GET /api/patterns-doc/{pattern_id}` - 获取反模式详细文档

## 反模式说明

### 1. Magic Number（魔法数字）

**描述**：使用魔法数字而非有意义的常量

**为什么不好**：魔法数字使代码难以理解和维护，修改时容易出错

**如何修复**：使用命名常量

**示例**：
```python
# 反模式代码
def calculate():
    x = 1
    y = 2
    return x + y

# 修复后
MAX_RETRY = 3
TIMEOUT = 30
def calculate():
    x = MAX_RETRY
    y = TIMEOUT
    return x + y
```

### 2. God Class（上帝类）

**描述**：类承担过多职责，违反单一职责原则

**为什么不好**：God Class 难以测试、理解和维护

**如何修复**：将类拆分为多个职责单一的类

### 3. Long Method（长方法）

**描述**：方法过长，违反单一职责原则

**为什么不好**：长方法难以理解、测试和维护

**如何修复**：将长方法拆分为多个小方法

### 4. Empty Catch（空 Catch）

**描述**：空 catch 块，忽略异常

**为什么不好**：空 catch 块会隐藏错误，导致问题难以调试

**如何修复**：在 catch 块中添加适当的错误处理或日志记录

### 5. Duplicate Code（重复代码）

**描述**：代码重复，违反 DRY 原则

**为什么不好**：重复代码增加维护成本，容易产生不一致

**如何修复**：提取公共代码为函数或类

## 项目结构

```
anti-refactoring-generator/
├── main.py                 # FastAPI 应用主文件
├── auth.py                 # 用户认证模块
├── database.py             # 数据库操作模块
├── requirements.txt        # Python 依赖
├── README.md               # 项目文档
├── buymeacoffee.png        # 打赏图片
├── src/
│   ├── __init__.py
│   ├── parser.py           # Python 代码解析器
│   ├── js_parser.py        # JavaScript 代码解析器
│   ├── patterns.py         # 反模式规则定义
│   ├── patterns_doc.py     # 反模式文档
│   ├── logger.py           # 日志配置
│   └── timeout.py          # 超时处理
├── static/
│   ├── css/
│   │   └── style.css       # 样式文件
│   └── js/
│       └── app.js          # 前端 JavaScript
├── templates/
│   └── base.html           # 主页模板
├── tests/                  # 单元测试
│   ├── test_parser.py
│   ├── test_patterns.py
│   └── test_generator.py
└── logs/                   # 日志文件目录
```

## 配置

### 环境变量

可以在 `main.py` 中修改以下配置：

```python
# 服务器配置
app = FastAPI(
    title="Anti-Refactoring Generator",
    description="Generate code that violates best practices for educational purposes",
    version="1.0.0"
)

# 超时时间（秒）
TIMEOUT_SECONDS = 30  # 代码生成超时
PARSE_TIMEOUT = 10    # 代码解析超时
```

### 日志配置

日志文件存储在 `logs/app.log`，按大小轮转（10MB/个，保留 5 个备份）。

## 性能优化

- Jinja2 模板缓存已启用
- 代码解析和生成有超时保护
- 所有 API 操作都有日志记录
- 使用异步处理提升性能

## 测试

运行所有单元测试：

```bash
pytest tests/ -v
```

测试覆盖率：45 个测试用例，覆盖所有核心功能。

## 故障排除

### 端口被占用

如果端口 8000 被占用，可以修改 `main.py` 中的端口：

```python
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### 数据库错误

确保 `history.db` 文件存在且有写入权限。

### 认证失败

检查 JWT token 是否有效，token 有效期为 24 小时。

## 许可证

本项目仅用于教育和学习目的。

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
