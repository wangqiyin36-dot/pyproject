#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
两数之和解决方案
功能：在整数数组中找出和为目标值的两个整数，并返回它们的数组下标
"""


from urllib3 import request


def two_sum(nums, target):
    """
    查找两数之和为目标值的索引
    
    参数:
        nums: 整数数组
        target: 目标和值
    
    返回:
        包含两个索引的列表，如果找不到则返回空列表
    """
    # 使用哈希表（字典）存储已遍历过的数字及其索引
    # 这样可以将时间复杂度从O(n²)降低到O(n)
    nums_dict={}
    for i ,num in enumerate(nums):
        # 计算当前数字的补数（目标值减去当前数字）
        com=target-num
        if com in nums_dict:
            return [nums_dict[com], i]
        # 如果补数不在字典中，将当前数字及其索引添加到字典中
        nums_dict[num]=i



def main():
    """
    主函数，用于测试two_sum函数
    """
    # 测试用例1：基本示例
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = two_sum(nums1, target1)
    print(f"测试用例1: nums = {nums1}, target = {target1}")
    print(f"结果: {result1}")  # 应输出 [0, 1]
    print()
    
    # 测试用例2：有负数的情况
    nums2 = [3, 2, -3, 4]
    target2 = 0
    result2 = two_sum(nums2, target2)
    print(f"测试用例2: nums = {nums2}, target = {target2}")
    print(f"结果: {result2}")  # 应输出 [0, 2]
    print()
    
    # 测试用例3：无法找到解的情况
    nums3 = [1, 2, 3, 4]
    target3 = 8
    result3 = two_sum(nums3, target3)
    print(f"测试用例3: nums = {nums3}, target = {target3}")
    print(f"结果: {result3}")  # 应输出 []
    print()
    
    # 测试用例4：包含重复元素的情况
    nums4 = [3, 3]
    target4 = 6
    result4 = two_sum(nums4, target4)
    print(f"测试用例4: nums = {nums4}, target = {target4}")
    print(f"结果: {result4}")  # 应输出 [0, 1]
    print()


if __name__ == "__main__":
    # 当直接运行此脚本时，执行主函数
    main()



l1=["eat", "tea", "tan", "ate", "nat", "bat"]
ldict={}
for s in l1:
    l2=''.join(sorted(s))
    #print(l2)
    if l2 not in ldict:
        ldict[l2]=[s]
       # print(ldict)
    else:
        ldict[l2].append(s)
        #print(ldict)

print(ldict.values())