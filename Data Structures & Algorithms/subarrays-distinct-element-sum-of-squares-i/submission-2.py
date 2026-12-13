class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        ans = 0
        for i in range(1,len(nums)+1):
            for j in range(0,len(nums)-i+1):
                l = len(set(nums[j:i+j]))
                ans += (l*l)
        return ans
