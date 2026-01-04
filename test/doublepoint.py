class point:
    def __init__(self, x=0):  # 设置默认参数，使实例化时可以不传入参数
        self.val = x
        self.next = None
    # 有序数组的 Two Sum，求有序的数组中，两个数之和等于目标值的数组，是则返回元素的位置
    def two_sum_sorted(self, nums: list[int], target: int) -> list[int]:
        left, right = 0, len(nums) - 1
        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == target:
                return [left + 1, right + 1]  # 题目要求索引从1开始
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        return []  # 没有找到符合条件的两个数
        
    #将数组中的0移动到最后，且不改变其他元素的顺序
    def moveZeroes(self, nums: list[int]) -> None:
        slow=0
        for i in range(len(nums)):
            if nums[slow]==0 and nums[i]!=0:
                nums[slow],nums[i]=nums[i],nums[slow]
                slow+=1
        return nums
# 示例：检测链表中是否有环
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def has_cycle(head: ListNode) -> bool:
    if not head or not head.next:
        return False
    
    # 初始化快慢指针
    slow = head
    fast = head
    
    while fast and fast.next:
        # 慢指针每次移动一步
        slow = slow.next
        # 快指针每次移动两步
        fast = fast.next.next
        
        # 如果两指针相遇，说明有环
        if slow == fast:
            return True
    
    return False  





def test():
    p=point()
    nums = [2, 7, 11, 15]
    target = 9
    print(f"输入: nums = {nums}, target = {target}")
    result = p.two_sum_sorted(nums, target)
    print(f"输出: {result}")
    #将0移动到最后
    nums2 = [0,1,0,3,12]
    print(f"输入: nums = {nums2}")
    result = p.moveZeroes(nums2)
    print(f"移动0到最后，且不改变顺序输出: {result}")



if __name__ == "__main__":
    test()
        
