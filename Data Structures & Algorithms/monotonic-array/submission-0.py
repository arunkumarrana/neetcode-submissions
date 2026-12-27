class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        incr = 0
        decr = 0
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                incr=1
            elif nums[i]<nums[i-1]:
                decr=1
            if incr&decr:return False
        return True