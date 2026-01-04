#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字符串分割成单个字母的多种方法示例

此脚本演示了在Python中将字符串分割成单个字母的几种常用方法，
包括直接遍历、list()函数、列表推导式等。
"""

def string_to_chars_demo():
    """演示字符串分割成单个字母的多种方法"""
    
    # 测试字符串
    test_string = "Python字符串分割"
    
    print(f"原始字符串: '{test_string}'")
    print("-" * 50)
    
    # 方法1: 直接使用list()函数 - 最简单直接的方法
    print("方法1: 使用list()函数")
    chars_list = list(test_string)
    print(f"结果: {chars_list}")
    print(f"类型: {type(chars_list)}")
    print("-" * 50)
    
    # 方法2: 列表推导式 - 更灵活，可以添加条件
    print("方法2: 使用列表推导式")
    chars_list2 = [char for char in test_string]
    print(f"结果: {chars_list2}")
    
    # 带条件的列表推导式示例 (例如: 只保留字母和数字)
    print("带条件的列表推导式示例 (只保留字母和数字):")
    filtered_chars = [char for char in test_string if char.isalnum()]
    print(f"结果: {filtered_chars}")
    print("-" * 50)
    
    # 方法3: for循环手动构建列表 - 最基础的方法
    print("方法3: 使用for循环")
    chars_list3 = []
    for char in test_string:
        chars_list3.append(char)
    print(f"结果: {chars_list3}")
    print("-" * 50)
    
    # 方法4: 使用字符串索引 - 获取特定位置的字符
    print("方法4: 使用字符串索引")
    print("第3个字符:", test_string[2])  # Python索引从0开始
    print("字符列表:", [test_string[i] for i in range(len(test_string))])
    print("-" * 50)
    
    # 方法5: 使用map()函数 - 函数式编程风格
    print("方法5: 使用map()函数")
    chars_list5 = list(map(lambda x: x, test_string))
    print(f"结果: {chars_list5}")
    print("-" * 50)
    
    # 方法6: 使用拆包操作 - 创建包含所有字符的元组
    print("方法6: 使用拆包操作创建元组")
    chars_tuple = tuple(test_string)
    print(f"结果: {chars_tuple}")
    print(f"类型: {type(chars_tuple)}")
    print("-" * 50)
    
    # 实际应用示例: 计算每个字符的出现次数
    print("应用示例: 计算每个字符的出现次数")
    char_count = {}
    for char in test_string:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    print(f"字符计数结果: {char_count}")
    
    # 中文汉字处理示例
    print("\n中文汉字处理示例:")
    chinese_string = "你好，世界！"
    print(f"中文字符串: '{chinese_string}'")
    print(f"分割结果: {list(chinese_string)}")


def main():
    """主函数"""
    print("字符串分割成单个字母的多种方法演示")
    print("=" * 50)
    string_to_chars_demo()


if __name__ == "__main__":
    main()