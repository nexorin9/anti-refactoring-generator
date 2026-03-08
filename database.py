"""
数据库模块
使用 SQLite 存储用户生成的代码历史
"""

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional
import json

# 数据库文件路径
DB_FILE = Path(__file__).parent / "history.db"


def get_db_connection():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库表"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 创建历史记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            pattern TEXT NOT NULL,
            original_code TEXT NOT NULL,
            generated_code TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()


def save_history(username: str, pattern: str, original_code: str, generated_code: str) -> int:
    """
    保存历史记录

    Args:
        username: 用户名
        pattern: 反模式类型
        original_code: 原始代码
        generated_code: 生成的代码

    Returns:
        记录 ID
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO history (username, pattern, original_code, generated_code)
        VALUES (?, ?, ?, ?)
    ''', (username, pattern, original_code, generated_code))

    record_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return record_id


def get_user_history(username: str, limit: int = 50) -> List[Dict[str, Any]]:
    """
    获取用户的历史记录

    Args:
        username: 用户名
        limit: 返回记录数量限制

    Returns:
        历史记录列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, pattern, original_code, generated_code, created_at
        FROM history
        WHERE username = ?
        ORDER BY created_at DESC
        LIMIT ?
    ''', (username, limit))

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def delete_history(username: str, record_id: int) -> bool:
    """
    删除历史记录

    Args:
        username: 用户名
        record_id: 记录 ID

    Returns:
        是否删除成功
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        DELETE FROM history
        WHERE id = ? AND username = ?
    ''', (record_id, username))

    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()

    return deleted


def delete_user_history(username: str) -> int:
    """
    删除用户的所有历史记录

    Args:
        username: 用户名

    Returns:
        删除的记录数量
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        DELETE FROM history
        WHERE username = ?
    ''', (username,))

    deleted = cursor.rowcount
    conn.commit()
    conn.close()

    return deleted


def get_all_history(limit: int = 100) -> List[Dict[str, Any]]:
    """
    获取所有用户的历史记录（管理员功能）

    Args:
        limit: 返回记录数量限制

    Returns:
        历史记录列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, username, pattern, original_code, generated_code, created_at
        FROM history
        ORDER BY created_at DESC
        LIMIT ?
    ''', (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]