class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # 创建集合以去除重复元素并实现O(1)时间复杂度的查找
        num_set = set(nums)
        max_length = 0
        
        # 遍历集合中的每个数字
        for num in num_set:
            # 只从连续序列的 起点开始计算
            # 即如果num-1不在集合中，那么num是某个连续序列的起点
            if num - 1 not in num_set:
                current_num = num
                current_length = 1
                
                # 向后查找连续的数字
                while current_num + 1 in num_set:
                    current_num += 1
                    current_length += 1
                
                # 更新最长连续序列长度
                max_length = max(max_length, current_length)
        
        return max_length


# 测试代码
def test_longest_consecutive():
    solution = Solution()
    
    # 测试用例1：示例输入
    nums1 = [100, 4, 200, 1, 3, 2]
    result1 = solution.longestConsecutive(nums1)
    print(f"测试用例1:\n输入: {nums1}\n最长连续序列长度: {result1}\n期望结果: 4 ([1,2,3,4])\n")
    
    # 测试用例2：包含重复元素
    nums2 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    result2 = solution.longestConsecutive(nums2)
    print(f"测试用例2:\n输入: {nums2}\n最长连续序列长度: {result2}\n期望结果: 9 ([0,1,2,3,4,5,6,7,8])\n")
    
    # 测试用例3：空数组
    nums3 = []
    result3 = solution.longestConsecutive(nums3)
    print(f"测试用例3:\n输入: {nums3}\n最长连续序列长度: {result3}\n期望结果: 0\n")
    
    # 测试用例4：只有一个元素的数组
    nums4 = [5]
    result4 = solution.longestConsecutive(nums4)
    print(f"测试用例4:\n输入: {nums4}\n最长连续序列长度: {result4}\n期望结果: 1\n")


if __name__ == "__main__":
    # 运行测试用例
    test_longest_consecutive()
    
    # 算法复杂度分析
    print("算法复杂度分析:")
    print("- 时间复杂度: O(n)")
    print("  解释: 虽然有嵌套循环，但每个元素最多被访问两次 (一次在外部for循环，一次在内部while循环)")
    print("- 空间复杂度: O(n)")
    print("  解释: 使用集合存储所有元素，占用O(n)空间")



#原始实现方法，有漏洞，多个连续只计算了一个
class Solution1:
    def longestConsecutive1(self, nums: List[int]) -> int:
         nums=set(nums)
         numsnew=list(nums)
         for i, num in enumerate(nums):
            
            if (num-1) not in nums and (num+1) not in nums:
                numsnew.remove(num)
                print(f'删除{num}后 nums={nums}')         
         return len(numsnew)              