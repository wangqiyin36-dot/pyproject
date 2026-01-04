#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Python lambda表达式详解

lambda表达式是Python中的一种匿名函数，它可以在不定义常规函数的情况下创建小型的、一次性的函数对象。
本文件详细介绍lambda表达式的语法、用法和常见应用场景。
"""

# ===== 1. lambda表达式的基本语法 =====
print("="*50)
print("1. lambda表达式的基本语法")
print("="*50)

# lambda表达式的基本格式：lambda 参数: 表达式
# lambda是关键字，参数部分可以有多个参数，表达式部分是函数体

# 示例1：一个简单的lambda表达式，接受一个参数并返回其平方
square = lambda x: x ** 2
print(f"lambda x: x ** 2 对5的计算结果: {square(5)}")  # 输出: 25

# 示例2：多个参数的lambda表达式
sum_two = lambda x, y: x + y
print(f"lambda x, y: x + y 对3和4的计算结果: {sum_two(3, 4)}")  # 输出: 7

# 示例3：没有参数的lambda表达式
hello = lambda: "Hello, lambda!"
print(f"lambda: 'Hello, lambda!' 的执行结果: {hello()}")  # 输出: Hello, lambda!

# 示例4：带默认参数的lambda表达式
greet = lambda name="World": f"Hello, {name}!"
print(f"带默认参数的lambda表达式: {greet()}")  # 输出: Hello, World!
print(f"带默认参数的lambda表达式: {greet('Python')}")  # 输出: Hello, Python!

# ===== 2. lambda表达式与高阶函数结合使用 =====
print("\n" + "="*50)
print("2. lambda表达式与高阶函数结合使用")
print("="*50)

# lambda表达式常用于与高阶函数如map(), filter(), reduce()等结合使用

# 示例1：与map()函数结合 - 将列表中的每个元素平方，numbers是可迭代的对象，map()函数会对每个元素应用lambda表达式，返回包含结果的迭代器
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(f"map(lambda x: x ** 2, [1, 2, 3, 4, 5]) 结果: {squared_numbers}")  # 输出: [1, 4, 9, 16, 25]

# 示例2：与filter()函数结合 - 筛选列表中的偶数
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]) 结果: {even_numbers}")  # 输出: [2, 4]

# 示例3：与reduce()函数结合 - 计算列表中所有元素的和
from functools import reduce
sum_all = reduce(lambda x, y: x + y, numbers)
print(f"reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]) 结果: {sum_all}")  # 输出: 15

# ===== 3. lambda表达式在排序中的应用 =====
print("\n" + "="*50)
print("3. lambda表达式在排序中的应用")
print("="*50)

# 示例1：对列表按照元素长度排序
words = ["apple", "banana", "cherry", "date", "elderberry"]
words_sorted_by_length = sorted(words, key=lambda x: len(x))
print(f"按长度排序的单词列表: {words_sorted_by_length}")



# 示例2：对字典列表按照某个键排序
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35},
    {"name": "David", "age": 28}
]
people_sorted_by_age = sorted(people, key=lambda x: x["age"])
print(f"按年龄排序的人员列表: {people_sorted_by_age}")

# 示例3：逆序排序
people_sorted_by_age_desc = sorted(people, key=lambda x: x["age"], reverse=True)
print(f"按年龄降序排序的人员列表: {people_sorted_by_age_desc}")

# ===== 4. lambda表达式在列表推导式和生成器表达式中的应用 =====
print("\n" + "="*50)
print("4. lambda表达式在列表推导式和生成器表达式中的应用")
print("="*50)

# 示例1：列表推导式中使用lambda
transform_func = lambda x: x * 2
doubled_numbers = [transform_func(x) for x in numbers]
print(f"使用lambda函数的列表推导式: {doubled_numbers}")

# 示例2：条件列表推导式中使用lambda
is_even = lambda x: x % 2 == 0
result = [x if is_even(x) else x*2 for x in numbers]
print(f"条件列表推导式中使用lambda: {result}")  # 偶数不变，奇数乘2

# ===== 5. lambda表达式作为函数返回值 =====
print("\n" + "="*50)
print("5. lambda表达式作为函数返回值")
print("="*50)

# 示例：创建一个函数工厂，生成不同的数学运算函数
def create_operation(operation):
    """根据操作类型返回对应的lambda函数"""
    if operation == "add":
        return lambda x, y: x + y
    elif operation == "subtract":
        return lambda x, y: x - y
    elif operation == "multiply":
        return lambda x, y: x * y
    elif operation == "divide":
        return lambda x, y: x / y if y != 0 else None

# 创建各种操作函数
add_func = create_operation("add")
subtract_func = create_operation("subtract")
multiply_func = create_operation("multiply")
divide_func = create_operation("divide")

print(f"add_func(10, 5) = {add_func(10, 5)}")       # 输出: 15
print(f"subtract_func(10, 5) = {subtract_func(10, 5)}")  # 输出: 5
print(f"multiply_func(10, 5) = {multiply_func(10, 5)}")  # 输出: 50
print(f"divide_func(10, 5) = {divide_func(10, 5)}")    # 输出: 2.0
print(f"divide_func(10, 0) = {divide_func(10, 0)}")    # 输出: None

# ===== 6. lambda表达式的实际应用案例 =====
print("\n" + "="*50)
print("6. lambda表达式的实际应用案例")
print("="*50)

# 示例1：对复杂数据结构进行排序
students = [
    {"name": "Alice", "score": 85, "attendance": 90},
    {"name": "Bob", "score": 92, "attendance": 85},
    {"name": "Charlie", "score": 88, "attendance": 95},
    {"name": "David", "score": 90, "attendance": 88}
]

# 按分数排序，如果分数相同则按出勤率排序
students_sorted = sorted(students, key=lambda x: (x["score"], x["attendance"]), reverse=True)
print("按分数和出勤率排序的学生列表:")
for student in students_sorted:
    print(f"  {student['name']}: 分数={student['score']}, 出勤率={student['attendance']}")

# 示例2：处理数据转换
# 假设有一个温度列表，需要将摄氏度转换为华氏度
celsius_temps = [0, 20, 37, 100]
# 使用lambda和map进行转换: 华氏度 = 摄氏度 * 9/5 + 32
fahrenheit_temps = list(map(lambda x: x * 9/5 + 32, celsius_temps))
print(f"摄氏度列表: {celsius_temps}")
print(f"转换后的华氏度列表: {fahrenheit_temps}")

# 示例3：快速筛选数据
products = [
    {"name": "手机", "price": 3999, "stock": 100},
    {"name": "笔记本电脑", "price": 5999, "stock": 50},
    {"name": "平板电脑", "price": 2999, "stock": 200},
    {"name": "智能手表", "price": 1999, "stock": 300}
]

# 筛选价格大于3000且库存大于60的产品
expensive_products = list(filter(lambda x: x["price"] > 3000 and x["stock"] > 60, products))
print("价格大于3000且库存大于60的产品:")
for product in expensive_products:
    print(f"  {product['name']}: 价格={product['price']}, 库存={product['stock']}")

# ===== 7. lambda表达式与普通函数的对比 =====
print("\n" + "="*50)
print("7. lambda表达式与普通函数的对比")
print("="*50)

# 普通函数定义
def square_function(x):
    return x ** 2

# 等效的lambda表达式
square_lambda = lambda x: x ** 2

print(f"普通函数计算5的平方: {square_function(5)}")
print(f"lambda表达式计算5的平方: {square_lambda(5)}")

print("\nlambda表达式的优势:")
print("1. 语法简洁，适合单行操作")
print("2. 可以直接在需要函数的地方定义，无需预先命名")
print("3. 与高阶函数结合使用时更加优雅")
print("\nlambda表达式的限制:")
print("1. 只能包含一个表达式")
print("2. 不能包含复杂的控制结构(如循环、条件语句等)，除非使用条件表达式")
print("3. 可读性可能较差，特别是对于复杂逻辑")

# ===== 8. lambda表达式中的条件表达式 =====
print("\n" + "="*50)
print("8. lambda表达式中的条件表达式")
print("="*50)

# lambda表达式中可以使用三元条件运算符（条件表达式）
# 语法: lambda 参数: 表达式1 if 条件 else 表达式2

# 示例1：判断一个数是否为正数
is_positive = lambda x: "正数" if x > 0 else "非正数"
print(f"3是: {is_positive(3)}")
print(f"0是: {is_positive(0)}")
print(f"-5是: {is_positive(-5)}")

# 示例2：简单的绝对值函数
absolute = lambda x: x if x >= 0 else -x
print(f"3的绝对值: {absolute(3)}")
print(f"-7的绝对值: {absolute(-7)}")

# 示例3：多条件判断（嵌套的条件表达式）
grade = lambda score: "优秀" if score >= 90 else "良好" if score >= 80 else "及格" if score >= 60 else "不及格"
print(f"95分等级: {grade(95)}")
print(f"78分等级: {grade(78)}")
print(f"55分等级: {grade(55)}")

# ===== 总结 =====
print("\n" + "="*50)
print("lambda表达式总结")
print("="*50)
print("lambda表达式是Python中强大而灵活的功能，特别适合以下场景:")
print("1. 需要一个简单的、一次性使用的函数")
print("2. 作为高阶函数的参数（如map、filter、sorted等）")
print("3. 用于函数式编程风格")
print("4. 创建闭包或函数工厂")
print("\n记住：对于复杂逻辑，应该使用常规函数以提高可读性和可维护性。")

print("\n所有示例运行完毕!")