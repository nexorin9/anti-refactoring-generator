# Anti-Pattern Documentation

PATTERNS = {
    "magic-number": {
        "name": "Magic Number",
        "description": "使用魔法数字而非有意义的常量",
        "why_bad": "魔法数字使代码难以理解和维护。例如，使用 42 而不是 MAX_RETRY_COUNT，读者无法理解这个数字的含义。",
        "example": "❌ Bad: return x * 42 + 5\n✅ Good: return x * MAX_RETRY_COUNT + MAX_DELAY",
        "anti_pattern": "将所有数字替换为无意义的数字（如 42）"
    },
    "god-class": {
        "name": "God Class",
        "description": "类承担过多职责，违反单一职责原则",
        "why_bad": "God Class 类似于上帝类，包含太多方法和属性，难以理解和维护。应该将职责拆分为多个小类。",
        "example": "❌ Bad: User 类同时处理用户信息、订单、支付等\n✅ Good: 拆分为 User、Order、Payment 等类",
        "anti_pattern": "将 God Class 拆分为多个无意义的类"
    },
    "long-method": {
        "name": "Long Method",
        "description": "方法过长，违反单一职责原则",
        "why_bad": "长方法难以理解和维护，应该将长方法拆分为多个小方法。",
        "example": "❌ Bad: 一个方法超过 50 行\n✅ Good: 拆分为多个小方法，每个方法只做一件事",
        "anti_pattern": "将长方法拆分为多个无意义的方法"
    },
    "empty-catch": {
        "name": "Empty Catch",
        "description": "空 catch 块，忽略异常",
        "why_bad": "空 catch 块会隐藏错误，导致问题难以调试。应该至少记录异常信息。",
        "example": "❌ Bad: except Exception: pass\n✅ Good: except Exception: logger.error('Error occurred')",
        "anti_pattern": "在空 catch 块中添加无意义的代码"
    },
    "duplicate-code": {
        "name": "Duplicate Code",
        "description": "代码重复，违反 DRY 原则",
        "why_bad": "重复代码增加维护成本，修改时需要多处同步。应该提取公共逻辑到单独的方法或类。",
        "example": "❌ Bad: 两个函数包含相同的代码\n✅ Good: 提取公共逻辑到单独的方法",
        "anti_pattern": "复制粘贴代码"
    }
}


def get_pattern_doc(pattern_id: str):
    """获取反模式说明文档"""
    return PATTERNS.get(pattern_id, {
        "name": "Unknown Pattern",
        "description": "未知反模式",
        "why_bad": "未知",
        "example": "未知",
        "anti_pattern": "未知"
    })