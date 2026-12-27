class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums)
        s = sum(nums)
        p = 0
        for i in range(n):
            if 2*p==s-nums[i]:
                return i
            p+=nums[i]
        return -1