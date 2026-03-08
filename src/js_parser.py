import esprima
import json
from typing import Dict, Any
import ast


def parse_javascript_code(code: str) -> Dict[str, Any]:
    """
    解析 JavaScript 代码并返回 AST 信息

    Args:
        code: JavaScript 代码字符串

    Returns:
        包含 AST 信息的字典
    """
    try:
        # 使用 esprima.parse 解析代码
        tree = esprima.parse(code, { "tolerant": True })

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
        for node in tree.body:
            if node.type == "FunctionDeclaration":
                result["statistics"]["num_functions"] += 1
            elif node.type == "ClassDeclaration":
                result["statistics"]["num_classes"] += 1
            elif node.type in ("ImportDeclaration", "ExportNamedDeclaration"):
                result["statistics"]["num_imports"] += 1

        # 提取主要节点类型
        for node in tree.body:
            try:
                node_info = {
                    "type": node.type,
                    "lineno": node.loc.start.line if node.loc else None,
                    "col_offset": node.loc.start.column if node.loc else None
                }

                # 添加特定节点的额外信息
                if node.type == "FunctionDeclaration":
                    node_info["name"] = node.id.name
                    node_info["params"] = [param.name for param in node.params]
                elif node.type == "ClassDeclaration":
                    node_info["name"] = node.id.name
                    node_info["superClass"] = node.superClass.name if node.superClass else None
                elif node.type == "ImportDeclaration":
                    node_info["source"] = node.source.value
                    node_info["specifiers"] = [spec.type for spec in node.specifiers]
                elif node.type == "ExportNamedDeclaration":
                    node_info["source"] = node.source.value if node.source else None
                    node_info["specifiers"] = [spec.type for spec in node.specifiers]

                result["ast"]["body"].append(node_info)
            except Exception as e:
                result["ast"]["errors"].append({
                    "type": node.type,
                    "error": str(e)
                })

        return result

    except Exception as e:
        return {
            "success": False,
            "error": type(e).__name__,
            "message": str(e)
        }


def validate_javascript_code(code: str) -> Dict[str, Any]:
    """
    验证 JavaScript 代码的语法

    Args:
        code: JavaScript 代码字符串

    Returns:
        验证结果字典
    """
    try:
        esprima.parse(code, { "tolerant": True })
        return {
            "valid": True,
            "message": "Code is syntactically valid"
        }
    except Exception as e:
        return {
            "valid": False,
            "message": f"Syntax error: {str(e)}",
            "error": str(e)
        }