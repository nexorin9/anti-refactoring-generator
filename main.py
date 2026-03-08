from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from src.parser import parse_python_code
from src.js_parser import parse_javascript_code
from src.patterns import get_all_patterns

# 创建 FastAPI 应用实例
app = FastAPI(
    title="Anti-Refactoring Generator",
    description="Generate code that violates best practices for educational purposes",
    version="1.0.0"
)

# 配置 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件目录
static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# 配置模板目录
templates_dir = Path(__file__).parent / "src" / "templates"
templates = Jinja2Templates(directory=str(templates_dir))


@app.get("/")
async def root(request):
    """返回主页"""
    return templates.TemplateResponse(
        "base.html",
        {"request": request}
    )


@app.get("/api/parse")
async def parse_code(code: str):
    """
    解析 Python 代码并返回 AST 信息

    Args:
        code: Python 代码字符串

    Returns:
        AST 解析结果
    """
    result = parse_python_code(code)
    return result


@app.get("/api/parse-js")
async def parse_js_code(code: str):
    """
    解析 JavaScript 代码并返回 AST 信息

    Args:
        code: JavaScript 代码字符串

    Returns:
        AST 解析结果
    """
    result = parse_javascript_code(code)
    return result


@app.get("/api/patterns")
async def get_patterns():
    """
    获取所有反模式规则列表

    Returns:
        反模式规则列表
    """
    return get_all_patterns()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)