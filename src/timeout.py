import asyncio
from functools import wraps
from typing import Callable, Any
from src.logger import logger
from fastapi import HTTPException


def timeout(seconds: int = 30):
    """
    超时装饰器

    Args:
        seconds: 超时时间（秒）

    Returns:
        装饰后的函数
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            try:
                return await asyncio.wait_for(func(*args, **kwargs), timeout=seconds)
            except asyncio.TimeoutError:
                logger.error(f"Function {func.__name__} timed out after {seconds} seconds")
                raise HTTPException(
                    status_code=504,
                    detail=f"请求超时，请稍后重试（超过 {seconds} 秒）"
                )
            except Exception as e:
                logger.error(f"Error in {func.__name__}: {str(e)}", exc_info=True)
                raise HTTPException(
                    status_code=500,
                    detail=f"服务器内部错误: {str(e)}"
                )
        return wrapper
    return decorator