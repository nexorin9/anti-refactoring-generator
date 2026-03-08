from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Form
from pathlib import Path
from src.parser import parse_python_code
from src.js_parser import parse_javascript_code
from src.patterns import get_all_patterns, MagicNumberRule, GodClassRule, LongMethodRule, EmptyCatchRule, DuplicateCodeRule
from src.patterns_doc import PATTERNS
from auth import register_user, login_user, get_current_user, verify_token
from database import init_db, save_history, get_user_history, delete_history, delete_user_history

# 创建 FastAPI 应用实例
app = FastAPI(
    title="Anti-Refactoring Generator",
    description="Generate code that violates best practices for educational purposes",
    version="1.0.0"
)

# 认证依赖
security = HTTPBearer()


async def get_current_user_from_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """从 token 获取当前用户"""
    token = credentials.credentials
    result = verify_token(token)
    if not result["valid"]:
        raise HTTPException(status_code=401, detail=result["message"])
    return result["username"]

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

# 初始化数据库
init_db()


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


@app.get("/api/patterns-doc/{pattern_id}")
async def get_pattern_doc(pattern_id: str):
    """
    获取指定反模式的详细文档

    Args:
        pattern_id: 反模式 ID

    Returns:
        反模式文档
    """
    pattern = PATTERNS.get(pattern_id)
    if not pattern:
        raise HTTPException(status_code=404, detail="Pattern not found")
    return pattern


@app.get("/api/generate/magic-number")
async def generate_magic_number(code: str, user: str = Depends(get_current_user_from_token)):
    """
    生成魔法数字反模式代码

    Args:
        code: Python 代码字符串

    Returns:
        反模式代码
    """
    rule = MagicNumberRule()
    result = rule.generate_anti_pattern(code)
    return {
        "pattern": rule.name,
        "description": rule.description,
        "code": result
    }


@app.get("/api/generate/god-class")
async def generate_god_class(code: str, user: str = Depends(get_current_user_from_token)):
    """
    生成 God Class 反模式代码

    Args:
        code: Python 代码字符串

    Returns:
        反模式代码
    """
    rule = GodClassRule()
    result = rule.generate_anti_pattern(code)
    return {
        "pattern": rule.name,
        "description": rule.description,
        "code": result
    }


@app.get("/api/generate/long-method")
async def generate_long_method(code: str, user: str = Depends(get_current_user_from_token)):
    """
    生成 Long Method 反模式代码

    Args:
        code: Python 代码字符串

    Returns:
        反模式代码
    """
    rule = LongMethodRule()
    result = rule.generate_anti_pattern(code)
    return {
        "pattern": rule.name,
        "description": rule.description,
        "code": result
    }


@app.get("/api/generate/duplicate-code")
async def generate_duplicate_code(code: str, user: str = Depends(get_current_user_from_token)):
    """
    生成 Duplicate Code 反模式代码

    Args:
        code: Python 代码字符串

    Returns:
        反模式代码
    """
    rule = DuplicateCodeRule()
    result = rule.generate_anti_pattern(code)
    return {
        "pattern": rule.name,
        "description": rule.description,
        "code": result
    }


@app.get("/api/generate/empty-catch")
async def generate_empty_catch(code: str, user: str = Depends(get_current_user_from_token)):
    """
    生成 Empty Catch 反模式代码

    Args:
        code: Python 代码字符串

    Returns:
        反模式代码
    """
    rule = EmptyCatchRule()
    result = rule.generate_anti_pattern(code)
    return {
        "pattern": rule.name,
        "description": rule.description,
        "code": result
    }


# 用户认证 API
@app.post("/api/auth/register")
async def register(username: str = Form(...), password: str = Form(...)):
    """
    用户注册

    Args:
        username: 用户名
        password: 密码

    Returns:
        注册结果
    """
    result = register_user(username, password)
    return result


@app.post("/api/auth/login")
async def login(username: str = Form(...), password: str = Form(...)):
    """
    用户登录

    Args:
        username: 用户名
        password: 密码

    Returns:
        登录结果，包含 token
    """
    result = login_user(username, password)
    return result


@app.get("/api/auth/me")
async def get_current_user_info(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    获取当前用户信息

    Args:
        credentials: JWT token

    Returns:
        用户信息
    """
    token = credentials.credentials
    user = get_current_user(token)
    return {
        "username": user["username"],
        "valid": True
    }


# 历史记录 API
@app.get("/api/history")
async def get_history(username: str = Depends(get_current_user_from_token), limit: int = 50):
    """
    获取当前用户的历史记录

    Args:
        username: 用户名（从 token 获取）
        limit: 返回记录数量限制

    Returns:
        历史记录列表
    """
    history = get_user_history(username, limit)
    return {
        "username": username,
        "count": len(history),
        "history": history
    }


@app.post("/api/history")
async def save_history_record(
    pattern: str = Form(...),
    original_code: str = Form(...),
    generated_code: str = Form(...),
    user: str = Depends(get_current_user_from_token)
):
    """
    保存历史记录

    Args:
        pattern: 反模式类型
        original_code: 原始代码
        generated_code: 生成的代码
        user: 当前用户信息

    Returns:
        保存结果
    """
    record_id = save_history(user, pattern, original_code, generated_code)
    return {
        "success": True,
        "record_id": record_id,
        "message": "历史记录已保存"
    }


@app.delete("/api/history/{record_id}")
async def delete_history_record(record_id: int, user: str = Depends(get_current_user_from_token)):
    """
    删除历史记录

    Args:
        record_id: 记录 ID
        user: 当前用户信息

    Returns:
        删除结果
    """
    success = delete_history(user, record_id)
    if success:
        return {
            "success": True,
            "message": "历史记录已删除"
        }
    else:
        raise HTTPException(status_code=404, detail="记录不存在或无权删除")


@app.post("/api/history/clear")
async def delete_all_history(user: str = Depends(get_current_user_from_token), confirm: str = Form(...)):
    """
    删除用户的所有历史记录

    Args:
        user: 当前用户信息
        confirm: 确认删除（必须为 "yes"）

    Returns:
        删除结果
    """
    if confirm != "yes":
        raise HTTPException(status_code=400, detail="必须确认删除")
    deleted = delete_user_history(user)
    return {
        "success": True,
        "deleted": deleted,
        "message": f"已删除 {deleted} 条历史记录"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)