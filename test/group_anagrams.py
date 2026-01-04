#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字母异位词分组算法实现

此脚本演示了如何将字符串数组中的字母异位词组合在一起。
字母异位词指的是由相同字母组成但排列顺序不同的单词。
"""

def group_anagrams(strs):
    """
    将字母异位词分组
    
    参数:
        strs: 字符串数组
        
    返回:
        包含字母异位词分组的二维列表
    """
    # 创建一个字典，用于存储异位词分组
    # 键: 排序后的字符串(作为异位词的唯一标识)
    # 值: 包含所有异位词的列表
    anagram_groups = {}
    
    # 遍历字符串数组中的每个单词
    for s in strs:
        # 将单词中的字符排序，得到排序后的字符串作为键
        # 排序后的字符串对于异位词来说是相同的
        sorted_str = ''.join(sorted(s))
        print(sorted_str)
        # 检查该键是否已存在于字典中
        if sorted_str in anagram_groups:
            # 如果存在，将当前单词添加到对应键的列表中
            anagram_groups[sorted_str].append(s)
            print(anagram_groups)
        else:
            # 如果不存在，创建一个新的字典，键对应列表并添加当前单词,因为一开始是不存在的，所以这里就已经创建了列表
            anagram_groups[sorted_str] = [s]
            
    # 返回字典中所有的值，即为分组后的二维列表
    return list(anagram_groups.values())


def print_result(result):
    """
    美化打印结果
    
    参数:
        result: 字母异位词分组后的二维列表
    """
    print("字母异位词分组结果:")
    for i, group in enumerate(result):
        print(f"组 {i+1}: {group}")


def test_group_anagrams():
    """
    测试字母异位词分组函数
    """
    # 测试用例1: 示例输入
    print("测试用例1:")
    strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(f"输入: {strs1}")
    result1 = group_anagrams(strs1)
    print_result(result1)
    print("\n-" * 30)
    
    # 测试用例2: 空字符串
    print("测试用例2:")
    strs2 = ["", "", "a"]
    print(f"输入: {strs2}")
    result2 = group_anagrams(strs2)
    print_result(result2)
    print("\n-" * 30)
    
    # 测试用例3: 单个字符
    print("测试用例3:")
    strs3 = ["a", "b", "c", "a"]
    print(f"输入: {strs3}")
    result3 = group_anagrams(strs3)
    print_result(result3)
    print("\n-" * 30)
    
    # 测试用例4: 大小写混合 (Python中区分大小写)
    print("测试用例4: 大小写混合")
    strs4 = ["Eat", "tea", "TAN", "nat"]
    print(f"输入: {strs4}")
    result4 = group_anagrams(strs4)
    print_result(result4)


def main():
    """
    主函数，运行字母异位词分组测试
    """
    print("字母异位词分组算法演示")
    print("=" * 50)
    test_group_anagrams()
    print("\n" + "=" * 50)
    print("算法说明:")
    print("- 时间复杂度: O(n * k log k)，其中n是单词数量，k是最长单词的长度")
    print("- 空间复杂度: O(n * k)，用于存储结果和哈希表")
    print("- 核心思想: 使用排序后的字符串作为异位词的唯一标识")


if __name__ == "__main__":
    main()



strs2dict={}
strs2= ["eat", "tea", "tan", "ate", "nat", "bat"]
strs2_sorted=[''.join(sorted(s)) for s in strs2]
s=''.join(sorted(strs2[0]))
print(f"排序后的第一个字符串: {s}")
print(f"排序后的字符串列表: {strs2_sorted}")
strs2dict[s]=[strs2[0]]
print(f"字典: {strs2dict}")
strs2dict[s].append(strs2[1])
print(f"字典增加一个元素: {strs2dict}")
