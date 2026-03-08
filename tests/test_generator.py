"""
测试生成器模块
"""
import pytest
from src.patterns import (
    MagicNumberRule,
    GodClassRule,
    LongMethodRule,
    EmptyCatchRule,
    DuplicateCodeRule
)


class TestGenerator:
    """测试代码生成器"""

    def test_magic_number_generator(self):
        """测试魔法数字生成器"""
        rule = MagicNumberRule()
        code = "def calculate():\n    x = 1\n    y = 2\n    return x + y"

        result = rule.generate_anti_pattern(code)

        # 验证所有数字都被替换为 42
        assert result.count("42") >= 2
        assert "def calculate():" in result
        assert "return x + y" in result

    def test_god_class_generator(self):
        """测试 God Class 生成器"""
        rule = GodClassRule()
        code = """
class User:
    def __init__(self):
        self.name = "John"

    def get_name(self):
        return self.name
"""

        result = rule.generate_anti_pattern(code)

        # 验证生成了反模式代码
        assert "Anti-Pattern: God Class Split" in result
        assert "class User:" in result
        assert "magic_number = 42" in result
        assert "evil_method_0" in result

    def test_long_method_generator(self):
        """测试 Long Method 生成器"""
        rule = LongMethodRule()
        code = "def calculate(self):\n    pass"

        result = rule.generate_anti_pattern(code)

        # 验证生成了反模式代码
        assert "Anti-Pattern: Long Method Split" in result
        assert "def calculate(self):" in result
        assert "evil_method_2" in result

    def test_empty_catch_generator(self):
        """测试 Empty Catch 生成器"""
        rule = EmptyCatchRule()
        code = """
try:
    x = 1 / 0
except Exception:
    pass
"""

        result = rule.generate_anti_pattern(code)

        # 验证生成了反模式代码
        assert "import random" in result
        assert "random.randint(0, 999)" in result

    def test_duplicate_code_generator(self):
        """测试 Duplicate Code 生成器"""
        rule = DuplicateCodeRule()
        code = "def hello(self):\n    pass"

        result = rule.generate_anti_pattern(code)

        # 验证生成了反模式代码
        assert "Anti-Pattern: Duplicate Code" in result
        assert "def hello(self):" in result
        assert "# Evil duplicate" in result
        assert "# Another evil duplicate" in result

    def test_generator_preserves_structure(self):
        """测试生成器保留代码结构"""
        rule = MagicNumberRule()
        code = """
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b
"""

        result = rule.generate_anti_pattern(code)

        # 验证类结构被保留
        assert "class Calculator:" in result
        assert "def add(self, a, b):" in result
        assert "def subtract(self, a, b):" in result

    def test_generator_handles_empty_code(self):
        """测试生成器处理空代码"""
        rule = MagicNumberRule()
        code = ""

        result = rule.generate_anti_pattern(code)

        assert result == ""

    def test_generator_handles_invalid_code(self):
        """测试生成器处理无效代码"""
        rule = MagicNumberRule()
        code = "invalid code with syntax error"

        result = rule.generate_anti_pattern(code)

        # 无效代码应返回原代码
        assert result == code

    def test_generator_handles_complex_code(self):
        """测试生成器处理复杂代码"""
        rule = MagicNumberRule()
        code = """
import os
import sys

class Config:
    def __init__(self):
        self.timeout = 30
        self.retry_count = 3

    def connect(self):
        return True
"""

        result = rule.generate_anti_pattern(code)

        # 验证复杂代码被处理
        assert "import os" in result
        assert "import sys" in result
        assert "class Config:" in result
        assert "def connect(self):" in result
        assert "42" in result

    def test_all_rules_have_name_and_description(self):
        """测试所有规则都有名称和描述"""
        rules = [
            MagicNumberRule(),
            GodClassRule(),
            LongMethodRule(),
            EmptyCatchRule(),
            DuplicateCodeRule()
        ]

        for rule in rules:
            assert hasattr(rule, "name")
            assert hasattr(rule, "description")
            assert isinstance(rule.name, str)
            assert isinstance(rule.description, str)
            assert len(rule.name) > 0
            assert len(rule.description) > 0

    def test_rule_detect_returns_dict(self):
        """测试规则检测方法返回字典"""
        rule = MagicNumberRule()
        code = "def hello():\n    print(42)"

        result = rule.detect_pattern(code)

        assert isinstance(result, dict)
        assert "detected" in result
        assert "count" in result