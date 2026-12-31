class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        
        while left < right:
            m = (left + right) // 2
            if m % 2 == 1:
                m -= 1
                
            if nums[m] == nums[m + 1]:
                left = m + 2
            else:
                right = m
                
        return nums[left]
