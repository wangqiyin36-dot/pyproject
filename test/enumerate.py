#- iterable ：可迭代对象（列表、元组、字符串、字典等）
#- start ：可选参数，索引的起始值，默认为0
#enumerate(iterable, start=0)
from typing import Any


fruits = ['苹果', '香蕉', '橙子', '葡萄']
for index,fruit in enumerate[str](fruits):
    print(f"索引 {index}: {fruit}")

word = 'Python'
for index, char in enumerate(word):
    print(f"位置 {index}: {char}")    

person = [{'name': '张三', 'age': 25, 'city': '北京'},
          {'name': '李四', 'age': 30, 'city': '上海'},
          {'name': '王五', 'age': 28, 'city': '广州'}]
for index, person_info in enumerate[dict[str, Any]](person):
    print(f"索引 {index}: 姓名={person_info['name']}, 年龄={person_info['age']}, 城市={person_info['city']}")
name_list=[person_info['name'] for person_info in person]
print(f"客户姓名列表: {name_list}")

import os

# 获取当前脚本所在目录
import os

# 获取当前脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))
# 构建完整的文件路径
file_path = os.path.join(script_dir, 'example.txt')

try:
    # 使用绝对路径打开文件
    with open(file_path, 'r', encoding='utf-8') as file:
        print(f"成功打开文件: {file_path}")
        print("\n客户信息解析结果:")
        print("=" * 50)
        
        # 跳过表头行
        header = next(file)
        print(f"表头: {header.strip()}")
        print("\n客户列表:")
        print("-" * 50)
        
        # 使用enumerate遍历文件，行号从1开始计数（从数据行开始）
        for line_num, line in enumerate(file, 1):
            # 去除行尾换行符和空白字符
            line_content = line.strip()
            # 分割客户名称和客户编号（假设是空格分隔）
            if line_content:
                # 尝试多种分割方式，处理可能的空格或制表符分隔，按空格分隔，为列表
                parts = line_content.split()
                if len(parts) >= 2:
                    # 假设第一个部分是客户名称，其余部分组合为客户编号
                    customer_name = parts[0]
                    #添加空格
                    customer_number = ' '.join(parts[1:])
                    print(f"第{line_num}条记录:")
                    print(f"  客户名称: {customer_name}")
                    print(f"  客户编号: {customer_number}")
                    print("-" * 50)
                else:
                    print(f"第{line_num}条记录: 格式异常 - {line_content}")

except FileNotFoundError:
    print(f"错误: 文件不存在 - {file_path}")
except UnicodeDecodeError:
    print(f"错误: 编码错误，无法解码文件")
except Exception as e:
    print(f"发生错误: {str(e)}")
