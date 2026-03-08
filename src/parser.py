import ast
import json
from typing import Dict, Any


def parse_python_code(code: str) -> Dict[str, Any]:
    """
    解析 Python 代码并返回 AST 信息

    Args:
        code: Python 代码字符串

    Returns:
        包含 AST 信息的字典
    """
    try:
        # 使用 ast.parse 解析代码
        tree = ast.parse(code)

        # 提取 AST 信息
        result = {
            "success": True,
            "ast": {
                "type": tree.__class__.__name__,
                "body": [],
                "errors": []
            },
            "statistics": {
                "num_statements": len(tree.body),
                "num_functions": 0,
                "num_classes": 0,
                "num_imports": 0
            }
        }

        # 统计信息
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                result["statistics"]["num_functions"] += 1
            elif isinstance(node, ast.ClassDef):
                result["statistics"]["num_classes"] += 1
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                result["statistics"]["num_imports"] += 1

        # 提取主要节点类型
        for node in tree.body:
            node_info = {
                "type": node.__class__.__name__,
                "lineno": node.lineno,
                "col_offset": node.col_offset
            }

            # 添加特定节点的额外信息
            if isinstance(node, ast.FunctionDef):
                node_info["name"] = node.name
                node_info["args"] = [arg.arg for arg in node.args.args]
            elif isinstance(node, ast.ClassDef):
                node_info["name"] = node.name
                node_info["bases"] = [ast.unparse(base) for base in node.bases]
            elif isinstance(node, ast.Import):
                node_info["names"] = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                node_info["module"] = node.module
                node_info["names"] = [alias.name for alias in node.names]

            result["ast"]["body"].append(node_info)

        return result

    except SyntaxError as e:
        return {
            "success": False,
            "error": "SyntaxError",
            "message": str(e),
            "lineno": e.lineno,
            "offset": e.offset,
            "text": e.text
        }
    except Exception as e:
        return {
            "success": False,
            "error": type(e).__name__,
            "message": str(e)
        }


def validate_python_code(code: str) -> Dict[str, Any]:
    """
    验证 Python 代码的语法

    Args:
        code: Python 代码字符串

    Returns:
        验证结果字典
    """
    try:
        ast.parse(code)
        return {
            "valid": True,
            "message": "Code is syntactically valid"
        }
    except SyntaxError as e:
        return {
            "valid": False,
            "message": f"Syntax error at line {e.lineno}: {e.msg}",
            "error": str(e)
        }