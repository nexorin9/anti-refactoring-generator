"""
用户认证模块
提供用户注册、登录和 JWT token 管理
"""

import jwt
import datetime
from typing import Dict, Any
from pathlib import Path
import json

# JWT 密钥（生产环境应该从环境变量读取）
SECRET_KEY = "anti-refactoring-secret-key-2026"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 小时

# 用户数据存储文件
USER_DATA_FILE = Path(__file__).parent / "users.json"


def load_users() -> Dict[str, Any]:
    """加载用户数据"""
    if USER_DATA_FILE.exists():
        with open(USER_DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_users(users: Dict[str, Any]):
    """保存用户数据"""
    with open(USER_DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=2, ensure_ascii=False)


def register_user(username: str, password: str) -> Dict[str, Any]:
    """
    用户注册

    Args:
        username: 用户名
        password: 密码

    Returns:
        注册结果
    """
    users = load_users()

    # 检查用户名是否已存在
    if username in users:
        return {
            "success": False,
            "message": "用户名已存在"
        }

    # 创建新用户
    users[username] = {
        "username": username,
        "password": password,  # 实际应用中应该使用哈希存储
        "created_at": datetime.datetime.now().isoformat()
    }

    save_users(users)

    return {
        "success": True,
        "message": "注册成功"
    }


def login_user(username: str, password: str) -> Dict[str, Any]:
    """
    用户登录

    Args:
        username: 用户名
        password: 密码

    Returns:
        登录结果，包含 token
    """
    users = load_users()

    # 检查用户名是否存在
    if username not in users:
        return {
            "success": False,
            "message": "用户名或密码错误"
        }

    # 验证密码
    if users[username]["password"] != password:
        return {
            "success": False,
            "message": "用户名或密码错误"
        }

    # 生成 JWT token
    token = create_token(username)

    return {
        "success": True,
        "message": "登录成功",
        "token": token,
        "username": username
    }


def create_token(username: str) -> str:
    """
    创建 JWT token

    Args:
        username: 用户名

    Returns:
        JWT token
    """
    payload = {
        "username": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=TOKEN_EXPIRE_MINUTES),
        "iat": datetime.datetime.utcnow()
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def verify_token(token: str) -> Dict[str, Any]:
    """
    验证 JWT token

    Args:
        token: JWT token

    Returns:
        验证结果
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {
            "valid": True,
            "username": payload.get("username")
        }
    except jwt.ExpiredSignatureError:
        return {
            "valid": False,
            "message": "Token 已过期"
        }
    except jwt.InvalidTokenError:
        return {
            "valid": False,
            "message": "无效的 Token"
        }


def get_current_user(token: str) -> Dict[str, Any]:
    """
    从 token 获取当前用户

    Args:
        token: JWT token

    Returns:
        用户信息
    """
    result = verify_token(token)
    if not result["valid"]:
        raise Exception(result["message"])

    return {
        "username": result["username"]
    }