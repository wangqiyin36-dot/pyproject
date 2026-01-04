#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Yield表达式用法详解与示例
本文件演示Python中yield关键字的各种用法，包括生成器、协程和上下文管理器等应用场景。
"""

print("========= Python yield表达式用法详解 =========\n")

# 第一部分：yield与生成器基础
print("第一部分：yield与生成器基础")
print("-" * 50)

# 示例1：基本的生成器函数
def simple_generator():
    """简单的生成器函数示例"""
    print("生成器开始执行")
    yield 1
    print("执行到第一个yield之后")
    yield 2
    print("执行到第二个yield之后")
    yield 3
    print("生成器执行结束")

print("示例1：基本的生成器函数")
gen = simple_generator()
print("创建生成器对象后，函数体尚未执行")
print(f"第一次调用next():")
print(next(gen))
print(f"第二次调用next():")
print(next(gen))
print(f"第三次调用next():")
print(next(gen))
print(f"第四次调用next() (会触发StopIteration异常):")
try:
    print(next(gen))
except StopIteration:
    print("捕获到StopIteration异常，生成器执行完毕")
print()

# 示例2：使用生成器函数生成斐波那契数列
def fibonacci(n):
    """使用生成器生成前n个斐波那契数列数字"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield b  # 产出当前斐波那契数
        a, b = b, a + b  # 计算下一个斐波那契数
        count += 1

print("示例2：使用生成器函数生成斐波那契数列")
print("前10个斐波那契数列数字:")
for num in fibonacci(10):
    print(num, end=" ")
print("\n")

# 示例3：生成器表达式（类似于列表推导式）
print("示例3：生成器表达式（类似于列表推导式）")
squares_gen = (x**2 for x in range(5))
print(f"生成器表达式: (x**2 for x in range(5))")
print("逐个获取元素:")
for square in squares_gen:
    print(f"平方值: {square}")
print()

# 示例4：生成器的惰性计算特性
def count_up_to(max_value):
    """演示生成器的惰性计算特性"""
    print(f"开始计数到{max_value}")
    count = 1
    while count <= max_value:
        print(f"即将产出: {count}")
        yield count
        print(f"产出后，继续执行，当前count: {count}")
        count += 1

print("示例4：生成器的惰性计算特性")
limited_gen = count_up_to(3)
print("创建生成器后，函数体尚未执行")
print(f"获取第一个元素:")
print(f"{next(limited_gen)}")
print(f"获取第二个元素:")
print(f"{next(limited_gen)}")
print(f"获取第三个元素:")
print(f"{next(limited_gen)}")
print()

# 第二部分：yield与next()、send()方法结合使用
print("第二部分：yield与next()、send()方法结合使用")
print("-" * 50)

# 示例5：使用send()方法与生成器交互
def echo_generator():
    """使用send()方法与生成器交互的示例"""
    print("生成器开始")
    received = yield  # 接收从send()发送的值
    print(f"接收到值: {received}")
    received = yield f"收到: {received}"  # 接收并产出值
    print(f"接收到另一个值: {received}")
    yield f"最后收到: {received}"
    print("生成器结束")

print("示例5：使用send()方法与生成器交互")
echo_gen = echo_generator()
print("第一步：调用next()启动生成器")
next(echo_gen)  # 启动生成器，执行到第一个yield处

print("\n第二步：发送'Hello'给生成器")
response = echo_gen.send("Hello")
print(f"从生成器获取的响应: {response}")

print("\n第三步：发送'World'给生成器")
response = echo_gen.send("World")
print(f"从生成器获取的最终响应: {response}")
print()

# 示例6：使用yield实现简单的协程（合作式多任务）
def task(name, iterations):
    """模拟一个简单的任务协程"""
    for i in range(iterations):
        print(f"Task {name} - iteration {i+1}")
        yield  # 让出控制权
    print(f"Task {name} completed")

def scheduler():
    """简单的协程调度器"""
    t1 = task("A", 3)
    t2 = task("B", 2)
    tasks = [t1, t2]
    
    # 循环直到所有任务完成
    while tasks:
        # 创建一个副本用于遍历，避免在迭代中修改列表
        for t in list(tasks):
            try:
                next(t)  # 执行一个任务的一步
            except StopIteration:
                tasks.remove(t)  # 任务完成，从列表中移除

print("示例6：使用yield实现简单的协程（合作式多任务）")
scheduler()
print()

# 示例7：使用yield from语法简化生成器嵌套
def inner_generator():
    """内部生成器"""
    yield "inner 1"
    yield "inner 2"

def outer_generator():
    """外部生成器，使用yield from调用内部生成器"""
    yield "outer 1"
    yield from inner_generator()  # 委托给内部生成器
    yield "outer 2"

print("示例7：使用yield from语法简化生成器嵌套")
print("使用yield from的输出:")
for item in outer_generator():
    print(item)
print()

# 第三部分：yield在上下文管理器和其他高级应用中的使用
print("第三部分：yield在上下文管理器和其他高级应用中的使用")
print("-" * 50)

# 示例8：使用yield实现上下文管理器（Python 3.3+中的contextmanager装饰器）
from contextlib import contextmanager

@contextmanager
def file_opener(filename, mode):
    """使用yield实现的文件打开上下文管理器"""
    print(f"打开文件: {filename}")
    file = open(filename, mode)
    try:
        yield file  # 产出文件对象给with语句使用
    finally:
        print(f"关闭文件: {filename}")
        file.close()

print("示例8：使用yield实现上下文管理器")
print("创建一个临时文件用于测试:")
temp_filename = "temp_yield_test.txt"

# 先创建测试文件
with open(temp_filename, 'w') as f:
    f.write("这是测试内容\n使用yield实现上下文管理器\n")
print(f"已创建测试文件: {temp_filename}")

# 使用我们的上下文管理器读取文件
print("\n使用自定义上下文管理器读取文件:")
try:
    with file_opener(temp_filename, 'r') as f:
        content = f.read()
        print(f"文件内容:\n{content}")
except Exception as e:
    print(f"发生错误: {e}")

# 清理测试文件
import os
os.remove(temp_filename)
print(f"已删除测试文件: {temp_filename}")
print()

# 示例9：使用yield实现数据处理管道
def read_lines(filename):
    """读取文件的每一行"""
    with open(filename, 'r') as f:
        for line in f:
            yield line.strip()

def filter_lines(lines, keyword):
    """过滤包含指定关键字的行"""
    for line in lines:
        if keyword in line:
            yield line

def process_lines(lines):
    """处理每一行，例如转换为大写"""
    for line in lines:
        yield line.upper()

print("示例9：使用yield实现数据处理管道")
print("创建一个临时文件用于数据处理管道测试:")

# 创建临时文件用于测试
pipeline_filename = "temp_pipeline_test.txt"
with open(pipeline_filename, 'w') as f:
    f.write("这是第一行数据\n")
    f.write("这是包含yield的第二行\n")
    f.write("这是第三行\n")
    f.write("yield是一个关键字\n")
    f.write("这是最后一行\n")
print(f"已创建测试文件: {pipeline_filename}")

# 构建数据处理管道
print("\n执行数据处理管道（读取文件 -> 过滤包含'yield'的行 -> 转换为大写）:")
lines = read_lines(pipeline_filename)
filtered_lines = filter_lines(lines, 'yield')
processed_lines = process_lines(filtered_lines)

# 执行管道并显示结果
print("处理结果:")
for line in processed_lines:
    print(f"> {line}")

# 清理测试文件
os.remove(pipeline_filename)
print(f"已删除测试文件: {pipeline_filename}")
print()

# 示例10：使用yield实现内存高效的大数据处理
def chunk_processor(data_source, chunk_size=1000):
    """分块处理大量数据，避免一次性加载全部数据到内存"""
    chunk = []
    for item in data_source:
        chunk.append(item)
        if len(chunk) >= chunk_size:
            yield chunk  # 产出一批数据进行处理
            chunk = []  # 清空chunk
    
    # 处理最后一批不足chunk_size的数据
    if chunk:
        yield chunk

print("示例10：使用yield实现内存高效的大数据处理")

# 模拟一个大型数据源
def large_data_source(size):
    for i in range(size):
        yield f"数据项 {i}"

print("模拟处理10000条数据，每次处理1000条:")
data_source = large_data_source(10000)
for i, chunk in enumerate(chunk_processor(data_source, chunk_size=1000)):
    print(f"处理第{i+1}批数据，包含 {len(chunk)} 条记录")
    # 在实际应用中，这里会对chunk进行处理
    # 例如写入数据库、进行分析等

print()
print("========= yield表达式用法总结 =========")
print("1. yield用于创建生成器函数，实现惰性求值")
print("2. 生成器函数返回生成器对象，可以使用next()或for循环迭代")
print("3. yield from语法用于简化生成器嵌套")
print("4. send()方法允许与生成器函数进行双向通信")
print("5. yield可以与contextmanager装饰器结合实现上下文管理器")
print("6. 生成器适合用于处理大数据流和实现数据处理管道")
print("7. 使用yield可以避免一次性将大量数据加载到内存中")
print("8. yield是Python中实现协程的基础")