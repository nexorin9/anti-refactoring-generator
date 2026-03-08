"""
测试反模式规则模块
"""
import pytest
from src.patterns import (
    MagicNumberRule,
    GodClassRule,
    LongMethodRule,
    EmptyCatchRule,
    DuplicateCodeRule,
    get_all_patterns
)


class TestMagicNumberRule:
    """测试魔法数字反模式规则"""

    def test_detect_magic_number(self):
        """测试检测魔法数字"""
        rule = MagicNumberRule()
        code = "def calculate():\n    x = 1\n    y = 2\n    return x + y"

        result = rule.detect_pattern(code)

        assert result["detected"] is True
        assert result["count"] == 2
        assert len(result["numbers"]) == 2

    def test_detect_no_magic_number(self):
        """测试检测无魔法数字"""
        rule = MagicNumberRule()
        code = "def calculate():\n    x = 100\n    y = 200\n    return x + y"

        result = rule.detect_pattern(code)

        # 100-999 范围内的数字被忽略
        assert result["detected"] is False
        assert result["count"] == 0

    def test_generate_anti_pattern(self):
        """测试生成反模式代码"""
        rule = MagicNumberRule()
        code = "def calculate():\n    x = 1\n    y = 2\n    return x + y"

        result = rule.generate_anti_pattern(code)

        assert "42" in result
        assert "def calculate():" in result
        assert "return x + y" in result

    def test_generate_anti_pattern_invalid_code(self):
        """测试生成反模式代码（无效代码）"""
        rule = MagicNumberRule()
        code = "invalid code"

        result = rule.generate_anti_pattern(code)

        assert result == code


class TestGodClassRule:
    """测试 God Class 反模式规则"""

    def test_detect_god_class(self):
        """测试检测 God Class"""
        rule = GodClassRule()
        code = """
class User:
    def __init__(self):
        self.name = "John"
        self.email = "john@example.com"

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_email(self):
        return self.email

    def set_email(self, email):
        self.email = email

    def save_to_database(self):
        pass

    def send_email(self):
        pass

    def validate(self):
        pass

    def delete(self):
        pass

    def update(self):
        pass

    def create(self):
        pass
"""

        result = rule.detect_pattern(code)

        assert result["detected"] is True
        assert result["total"] == 11

    def test_detect_no_god_class(self):
        """测试检测无 God Class"""
        rule = GodClassRule()
        code = "def hello():\n    print('Hello')"

        result = rule.detect_pattern(code)

        assert result["detected"] is False

    def test_generate_anti_pattern(self):
        """测试生成反模式代码"""
        rule = GodClassRule()
        code = """
class User:
    def __init__(self):
        self.name = "John"

    def get_name(self):
        return self.name
"""

        result = rule.generate_anti_pattern(code)

        assert "Anti-Pattern: God Class Split" in result
        assert "class User:" in result
        assert "magic_number = 42" in result
        assert "evil_method_0" in result

    def test_generate_anti_pattern_invalid_code(self):
        """测试生成反模式代码（无效代码）"""
        rule = GodClassRule()
        code = "invalid code"

        result = rule.generate_anti_pattern(code)

        assert result == code


class TestLongMethodRule:
    """测试 Long Method 反模式规则"""

    def test_detect_long_method(self):
        """测试检测长方法"""
        rule = LongMethodRule()
        code = """
def calculate(self):
    result = 0
    for i in range(100):
        result += i
    for j in range(100):
        result += j
    for k in range(100):
        result += k
    for l in range(100):
        result += l
    for m in range(100):
        result += m
    for n in range(100):
        result += n
    for o in range(100):
        result += o
    for p in range(100):
        result += p
    for q in range(100):
        result += q
    for r in range(100):
        result += r
    return result
"""

        result = rule.detect_pattern(code)

        assert result["detected"] is True
        assert result["lines"] > 20

    def test_detect_short_method(self):
        """测试检测短方法"""
        rule = LongMethodRule()
        code = "def hello():\n    print('Hello')"

        result = rule.detect_pattern(code)

        assert result["detected"] is False

    def test_generate_anti_pattern(self):
        """测试生成反模式代码"""
        rule = LongMethodRule()
        code = "def calculate(self):\n    pass"

        result = rule.generate_anti_pattern(code)

        assert "Anti-Pattern: Long Method Split" in result
        assert "def calculate(self):" in result
        assert "evil_method_2" in result

    def test_generate_anti_pattern_invalid_code(self):
        """测试生成反模式代码（无效代码）"""
        rule = LongMethodRule()
        code = "invalid code"

        result = rule.generate_anti_pattern(code)

        assert result == code


class TestEmptyCatchRule:
    """测试 Empty Catch 反模式规则"""

    def test_detect_empty_catch(self):
        """测试检测空 catch 块"""
        rule = EmptyCatchRule()
        code = """
try:
    x = 1 / 0
except Exception:
    pass
"""

        result = rule.detect_pattern(code)

        assert result["detected"] is True
        assert result["lineno"] is not None

    def test_detect_non_empty_catch(self):
        """测试检测非空 catch 块"""
        rule = EmptyCatchRule()
        code = """
try:
    x = 1 / 0
except Exception:
    print("Error occurred")
"""

        result = rule.detect_pattern(code)

        assert result["detected"] is False

    def test_generate_anti_pattern(self):
        """测试生成反模式代码"""
        rule = EmptyCatchRule()
        code = """
try:
    x = 1 / 0
except Exception:
    pass
"""

        result = rule.generate_anti_pattern(code)

        assert "import random" in result
        assert "random.randint(0, 999)" in result

    def test_generate_anti_pattern_invalid_code(self):
        """测试生成反模式代码（无效代码）"""
        rule = EmptyCatchRule()
        code = "invalid code"

        result = rule.generate_anti_pattern(code)

        assert result == code


class TestDuplicateCodeRule:
    """测试 Duplicate Code 反模式规则"""

    def test_detect_duplicate_code(self):
        """测试检测重复代码"""
        rule = DuplicateCodeRule()
        code = """
def add(a, b):
    return a + b

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
"""

        result = rule.detect_pattern(code)

        assert result["detected"] is True
        assert result["count"] == 2

    def test_detect_no_duplicate_code(self):
        """测试检测无重复代码"""
        rule = DuplicateCodeRule()
        code = "def hello():\n    print('Hello')"

        result = rule.detect_pattern(code)

        assert result["detected"] is False

    def test_generate_anti_pattern(self):
        """测试生成反模式代码"""
        rule = DuplicateCodeRule()
        code = "def hello(self):\n    pass"

        result = rule.generate_anti_pattern(code)

        assert "Anti-Pattern: Duplicate Code" in result
        assert "def hello(self):" in result
        assert "# Evil duplicate" in result
        assert "# Another evil duplicate" in result

    def test_generate_anti_pattern_invalid_code(self):
        """测试生成反模式代码（无效代码）"""
        rule = DuplicateCodeRule()
        code = "invalid code"

        result = rule.generate_anti_pattern(code)

        assert result == code


class TestGetAllPatterns:
    """测试获取所有反模式规则"""

    def test_get_all_patterns(self):
        """测试获取所有反模式规则列表"""
        patterns = get_all_patterns()

        assert len(patterns) == 5

        pattern_ids = [p["id"] for p in patterns]
        assert "magic-number" in pattern_ids
        assert "god-class" in pattern_ids
        assert "long-method" in pattern_ids
        assert "empty-catch" in pattern_ids
        assert "duplicate-code" in pattern_ids

        for pattern in patterns:
            assert "id" in pattern
            assert "name" in pattern
            assert "description" in pattern