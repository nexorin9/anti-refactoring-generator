"""
测试代码解析器模块
"""
import pytest
from src.parser import parse_python_code, validate_python_code
from src.js_parser import parse_javascript_code, validate_javascript_code


class TestPythonParser:
    """测试 Python 代码解析器"""

    def test_parse_simple_function(self):
        """测试解析简单函数"""
        code = "def hello():\n    print('Hello')\n    return 1"
        result = parse_python_code(code)

        assert result["success"] is True
        assert result["ast"]["type"] == "Module"
        assert len(result["ast"]["body"]) == 1
        assert result["ast"]["body"][0]["type"] == "FunctionDef"
        assert result["ast"]["body"][0]["name"] == "hello"
        assert result["statistics"]["num_functions"] == 1
        assert result["statistics"]["num_statements"] == 1

    def test_parse_class_with_methods(self):
        """测试解析包含类的代码"""
        code = """
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b
"""
        result = parse_python_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_classes"] == 1
        assert result["statistics"]["num_functions"] == 2

    def test_parse_with_imports(self):
        """测试解析包含导入的代码"""
        code = "import os\nimport sys\nfrom typing import List"
        result = parse_python_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_imports"] == 3

    def test_parse_empty_code(self):
        """测试解析空代码"""
        code = ""
        result = parse_python_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_statements"] == 0

    def test_parse_invalid_syntax(self):
        """测试解析无效语法"""
        code = "def hello():\n    print('Hello'\n    return 1"
        result = parse_python_code(code)

        assert result["success"] is False
        assert "error" in result

    def test_validate_valid_code(self):
        """测试验证有效代码"""
        code = "def hello():\n    print('Hello')"
        result = validate_python_code(code)

        assert result["valid"] is True

    def test_validate_invalid_code(self):
        """测试验证无效代码"""
        code = "def hello():\n    print('Hello'\n    return 1"
        result = validate_python_code(code)

        assert result["valid"] is False


class TestJavaScriptParser:
    """测试 JavaScript 代码解析器"""

    def test_parse_simple_function(self):
        """测试解析简单函数"""
        code = "function hello() {\n    console.log('Hello');\n    return 1;\n}"
        result = parse_javascript_code(code)

        assert result["success"] is True
        assert result["ast"]["type"] == "Script"
        assert len(result["ast"]["body"]) == 1
        assert result["ast"]["body"][0]["type"] == "FunctionDeclaration"
        assert result["ast"]["body"][0]["name"] == "hello"
        assert result["statistics"]["num_functions"] == 1
        assert result["statistics"]["num_statements"] == 1

    def test_parse_class(self):
        """测试解析类"""
        code = """
class Calculator {
    add(a, b) {
        return a + b;
    }
}
"""
        result = parse_javascript_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_classes"] == 1

    def test_parse_with_imports(self):
        """测试解析包含导入的代码"""
        code = "import os from 'os';\nimport sys from 'sys';"
        result = parse_javascript_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_imports"] == 2

    def test_parse_empty_code(self):
        """测试解析空代码"""
        code = ""
        result = parse_javascript_code(code)

        assert result["success"] is True
        assert result["statistics"]["num_statements"] == 0

    def test_validate_valid_code(self):
        """测试验证有效代码"""
        code = "function hello() { console.log('Hello'); }"
        result = validate_javascript_code(code)

        assert result["valid"] is True

    def test_validate_invalid_code(self):
        """测试验证无效代码"""
        code = "function hello() {\n    console.log('Hello'\n    return 1;"
        result = validate_javascript_code(code)

        assert result["valid"] is False