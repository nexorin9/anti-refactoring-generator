from abc import ABC, abstractmethod
from typing import Dict, Any, List
import ast


class AntiPatternRule(ABC):
    """反模式规则基类"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测代码中是否存在该反模式"""
        pass

    @abstractmethod
    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码"""
        pass


class MagicNumberRule(AntiPatternRule):
    """魔法数字反模式规则"""

    def __init__(self):
        super().__init__(
            name="magic-number",
            description="使用魔法数字而非有意义的常量"
        )

    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测魔法数字"""
        try:
            tree = ast.parse(code)
            magic_numbers = []

            for node in ast.walk(tree):
                if isinstance(node, ast.Num):
                    if not (100 <= node.n <= 999):  # 忽略常见的 100-999 范围
                        magic_numbers.append({
                            "line": node.lineno,
                            "column": node.col_offset,
                            "value": node.n
                        })

            return {
                "detected": len(magic_numbers) > 0,
                "count": len(magic_numbers),
                "numbers": magic_numbers
            }
        except:
            return {"detected": False, "count": 0, "numbers": []}

    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码：将所有数字替换为无意义的数字"""
        try:
            tree = ast.parse(code)
            result = ast.unparse(tree)

            # 将所有数字替换为 42
            import re
            result = re.sub(r'\b\d+\b', '42', result)

            return result
        except:
            return code


class GodClassRule(AntiPatternRule):
    """God Class 反模式规则"""

    def __init__(self):
        super().__init__(
            name="god-class",
            description("类承担过多职责，违反单一职责原则")
        )

    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测 God Class"""
        try:
            tree = ast.parse(code)

            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]
                    attributes = [n for n in node.body if isinstance(n, ast.Assign)]

                    return {
                        "detected": len(methods) + len(attributes) > 10,
                        "class_name": node.name,
                        "methods": len(methods),
                        "attributes": len(attributes),
                        "total": len(methods) + len(attributes)
                    }

            return {"detected": False, "class_name": None, "methods": 0, "attributes": 0, "total": 0}
        except:
            return {"detected": False, "class_name": None, "methods": 0, "attributes": 0, "total": 0}

    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码：将 God Class 拆分为多个无意义的类"""
        try:
            tree = ast.parse(code)

            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]

                    result = f"# Anti-Pattern: God Class Split\n\n"
                    result += f"class {node.name}:\n"
                    result += f"    def __init__(self):\n"
                    result += f"        self.magic_number = 42\n"
                    result += f"        self.magic_string = 'evil'\n"

                    for i, method in enumerate(methods):
                        result += f"\n    def evil_method_{i}(self):\n"
                        result += f"        pass\n"

                    return result

            return code
        except:
            return code


class LongMethodRule(AntiPatternRule):
    """Long Method 反模式规则"""

    def __init__(self):
        super().__init__(
            name="long-method",
            description("方法过长，违反单一职责原则")
        )

    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测长方法"""
        try:
            tree = ast.parse(code)

            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    lines = ast.get_source_segment(code, node).count('\n')

                    return {
                        "detected": lines > 20,
                        "method_name": node.name,
                        "lines": lines,
                        "threshold": 20
                    }

            return {"detected": False, "method_name": None, "lines": 0, "threshold": 20}
        except:
            return {"detected": False, "method_name": None, "lines": 0, "threshold": 20}

    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码：将长方法拆分为多个无意义的方法"""
        try:
            tree = ast.parse(code)

            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    result = f"# Anti-Pattern: Long Method Split\n\n"
                    result += f"def {node.name}(self):\n"
                    result += f"    # Evil method 1\n"
                    result += f"    pass\n\n"
                    result += f"def evil_method_2(self):\n"
                    result += f"    # Evil method 2\n"
                    result += f"    pass\n\n"
                    result += f"def evil_method_3(self):\n"
                    result += f"    # Evil method 3\n"
                    result += f"    pass\n"

                    return result

            return code
        except:
            return code


class EmptyCatchRule(AntiPatternRule):
    """Empty Catch 反模式规则"""

    def __init__(self):
        super().__init__(
            name="empty-catch",
            description("空 catch 块，忽略异常")
        )

    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测空 catch 块"""
        try:
            tree = ast.parse(code)

            for node in ast.walk(tree):
                if isinstance(node, ast.Try):
                    for handler in node.handlers:
                        if len(handler.body) == 1 and isinstance(handler.body[0], ast.Pass):
                            return {
                                "detected": True,
                                "lineno": handler.lineno,
                                "exception_type": ast.unparse(handler.type) if handler.type else "Exception"
                            }

            return {"detected": False, "lineno": None, "exception_type": None}
        except:
            return {"detected": False, "lineno": None, "exception_type": None}

    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码：在空 catch 块中添加无意义的代码"""
        try:
            tree = ast.parse(code)

            for node in ast.walk(tree):
                if isinstance(node, ast.Try):
                    for handler in node.handlers:
                        if len(handler.body) == 1 and isinstance(handler.body[0], ast.Pass):
                            # 在 pass 前添加无意义的代码
                            result = code[:node.end_lineno * 100]  # 简化处理
                            result = result.replace(
                                "pass",
                                "import random\nrandom.randint(0, 999)\npass"
                            )
                            return result

            return code
        except:
            return code


class DuplicateCodeRule(AntiPatternRule):
    """Duplicate Code 反模式规则"""

    def __init__(self):
        super().__init__(
            name="duplicate-code",
            description("代码重复，违反 DRY 原则")
        )

    def detect_pattern(self, code: str) -> Dict[str, Any]:
        """检测重复代码"""
        try:
            tree = ast.parse(code)

            # 简单的重复检测：查找重复的函数名
            function_names = []
            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    function_names.append(node.name)

            duplicates = [name for name in function_names if function_names.count(name) > 1]

            return {
                "detected": len(duplicates) > 0,
                "duplicates": duplicates,
                "count": len(duplicates)
            }
        except:
            return {"detected": False, "duplicates": [], "count": 0}

    def generate_anti_pattern(self, code: str) -> str:
        """生成反模式代码：复制粘贴代码"""
        try:
            tree = ast.parse(code)

            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    result = f"# Anti-Pattern: Duplicate Code\n\n"
                    result += f"def {node.name}(self):\n"
                    result += f"    pass\n\n"
                    result += f"# Evil duplicate\n"
                    result += f"def {node.name}(self):\n"
                    result += f"    pass\n\n"
                    result += f"# Another evil duplicate\n"
                    result += f"def {node.name}(self):\n"
                    result += f"    pass\n"

                    return result

            return code
        except:
            return code


# 所有反模式规则
ALL_PATTERNS = [
    MagicNumberRule(),
    GodClassRule(),
    LongMethodRule(),
    EmptyCatchRule(),
    DuplicateCodeRule()
]


def get_all_patterns() -> List[Dict[str, Any]]:
    """获取所有反模式规则列表"""
    return [
        {
            "id": pattern.name,
            "name": pattern.name.replace("-", " ").title(),
            "description": pattern.description
        }
        for pattern in ALL_PATTERNS
    ]