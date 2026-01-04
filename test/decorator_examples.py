# -*- coding: utf-8 -*-
"""
装饰器示例文件

本文件详细展示了Python装饰器的各种用法，包括：
1. 基本无参数装饰器
2. 带参数的装饰器
3. 类装饰器
4. 实际应用场景示例（计时、日志、缓存、权限验证等）
"""

import time
import functools
import hashlib
import json

# 示例1: 基本无参数装饰器 - 计时装饰器
def timer_decorator(func):
    """
    一个简单的计时装饰器
    用于测量函数执行时间
    """
    # 使用functools.wraps保持原函数的元数据（如函数名、文档字符串）
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # 记录开始时间
        start_time = time.time()
        try:
            # 调用原函数并获取返回值
            result = func(*args, **kwargs)
            return result
        finally:
            # 计算并打印执行时间
            end_time = time.time()
            execution_time = end_time - start_time
            print(f"函数 {func.__name__} 执行时间: {execution_time:.4f} 秒")
    return wrapper


# 使用基本装饰器
@timer_decorator
def slow_function(delay):
    """一个模拟耗时操作的函数"""
    time.sleep(delay)
    return f"等待了 {delay} 秒"


# 示例2: 带参数的装饰器 - 日志装饰器
def log_decorator(level="INFO"):
    """
    带参数的日志装饰器
    可以指定日志级别
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 打印日志信息
            print(f"[{level}] 调用函数 {func.__name__}")
            print(f"[{level}] 参数: args={args}, kwargs={kwargs}")
            try:
                result = func(*args, **kwargs)
                print(f"[{level}] 返回值: {result}")
                return result
            except Exception as e:
                print(f"[{level}] 错误: {e}")
                raise  # 重新抛出异常
        return wrapper
    return decorator


# 使用带参数的装饰器
@log_decorator(level="DEBUG")
def add(a, b):
    """一个简单的加法函数"""
    return a + b


# 示例3: 类装饰器
class CountCalls:
    """
    类装饰器，用于统计函数被调用的次数
    """
    def __init__(self, func):
        self.func = func
        self.call_count = 0
        # 使用functools.wraps保持原函数元数据
        functools.update_wrapper(self, func)
    
    def __call__(self, *args, **kwargs):
        # 每次调用增加计数
        self.call_count += 1
        print(f"函数 {self.func.__name__} 已被调用 {self.call_count} 次")
        # 调用原函数
        return self.func(*args, **kwargs)


# 使用类装饰器
@CountCalls
def multiply(a, b):
    """一个简单的乘法函数"""
    return a * b


# 示例4: 缓存装饰器 - 使用lru_cache
@functools.lru_cache(maxsize=128)
def fibonacci(n):
    """
    计算斐波那契数列（使用lru_cache缓存结果）
    """
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# 示例5: 自定义缓存装饰器
class CacheDecorator:
    """
    自定义缓存装饰器，支持缓存函数结果
    """
    def __init__(self):
        # 使用字典存储缓存
        self.cache = {}
    
    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 创建缓存键
            key_parts = [str(arg) for arg in args]
            key_parts.extend([f"{k}={v}" for k, v in sorted(kwargs.items())])
            key = f"{func.__name__}({','.join(key_parts)})"
            
            # 检查缓存中是否已有结果
            if key in self.cache:
                print(f"从缓存中获取结果: {key}")
                return self.cache[key]
            
            # 调用原函数并缓存结果
            result = func(*args, **kwargs)
            self.cache[key] = result
            print(f"缓存结果: {key} -> {result}")
            return result
        return wrapper


# 创建缓存装饰器实例
cache = CacheDecorator()

@cache
def expensive_computation(n):
    """一个模拟耗时计算的函数"""
    time.sleep(1)
    return n * n


# 示例6: 权限验证装饰器
def require_permission(required_permission):
    """
    权限验证装饰器
    用于验证用户是否具有执行函数的权限
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 假设当前用户权限存储在全局变量中（实际应用中应从会话或token中获取）
            current_user_permissions = ["read", "write"]
            
            if required_permission in current_user_permissions:
                print(f"权限验证通过: {required_permission}")
                return func(*args, **kwargs)
            else:
                raise PermissionError(f"需要权限: {required_permission}, 当前用户只有权限: {current_user_permissions}")
        return wrapper
    return decorator


@require_permission("write")
def create_resource(name):
    """创建资源的函数，需要write权限"""
    return f"资源 {name} 创建成功"


# 示例7: 装饰器链 - 多个装饰器组合使用
@timer_decorator  # 先应用timer_decorator
@log_decorator(level="INFO")  # 再应用log_decorator
@CountCalls  # 最后应用CountCalls类装饰器
def complex_operation(a, b, c):
    """一个复杂的操作函数，演示多个装饰器的使用"""
    time.sleep(0.5)
    return a + b * c


# 示例8: 带参数的类装饰器
class ParameterizedClassDecorator:
    """
    带参数的类装饰器
    """
    def __init__(self, prefix=""):
        self.prefix = prefix
    
    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            # 在结果前添加前缀
            return f"{self.prefix}{result}"
        return wrapper


@ParameterizedClassDecorator(prefix="结果: ")
def greet(name):
    """问候函数"""
    return f"你好, {name}!"


# 示例9: 上下文管理器装饰器
from contextlib import contextmanager

@contextmanager
def file_manager(file_path, mode):
    """
    文件管理上下文管理器
    确保文件正确打开和关闭
    """
    print(f"打开文件: {file_path}")
    file = open(file_path, mode)
    try:
        yield file  # 将文件对象传递给with语句
    finally:
        print(f"关闭文件: {file_path}")
        file.close()


# 示例10: 函数参数验证装饰器
def validate_params(**validators):
    """
    参数验证装饰器
    可以为函数的参数指定验证规则
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 将位置参数转换为关键字参数
            func_args = func.__code__.co_varnames[:func.__code__.co_argcount]
            args_dict = dict(zip(func_args, args))
            args_dict.update(kwargs)
            
            # 验证参数
            for param_name, validator in validators.items():
                if param_name in args_dict:
                    param_value = args_dict[param_name]
                    if not validator(param_value):
                        raise ValueError(f"参数 {param_name} 验证失败: {param_value}")
            
            # 调用原函数
            return func(*args, **kwargs)
        return wrapper
    return decorator


@validate_params(
    a=lambda x: isinstance(x, int) and x > 0,
    b=lambda x: isinstance(x, int) and x > 0
)
def divide(a, b):
    """除法函数，要求参数为正整数"""
    return a / b


# 主函数，演示所有装饰器的用法
# 演示装饰器的参数传递原理
def my_decorator(func):
    def wrapper(*args, **kwargs):  # 使用*args和**kwargs接收任意参数
        print("函数执行前")
        result = func(*args, **kwargs)  # 将参数传递给原函数
        print("函数执行后")
        return result
    return wrapper

@my_decorator  # 语法糖，等同于 say_hello = my_decorator(say_hello)
def say_hello():
    print("Hello!")
    return "Done"

@my_decorator  # 现在这个装饰器可以装饰带参数的函数了
def greet(name, message="Hello"):
    print(f"{message}, {name}!")
    return f"Greeted {name}"

# 测试装饰器的参数传递
if __name__ == "__main__":
    print("\n=== 装饰器参数传递原理演示 ===")
    print("\n1. 无参数函数测试:")
    result = say_hello()
    print(f"返回值: {result}")
    
    print("\n2. 带位置参数的函数测试:")
    result = greet("张三")
    print(f"返回值: {result}")
    
    print("\n3. 带位置参数和关键字参数的函数测试:")
    result = greet("李四", message="你好")
    print(f"返回值: {result}")
    
    print("\n" + "=" * 50)
    print("装饰器示例演示结束")
    print("=" * 50)