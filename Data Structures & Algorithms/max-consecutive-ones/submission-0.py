class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        t = 0
        for num in nums:
            if num==1:
                t+=1
            else:
                t=0
            ans = max(ans,t)
        return ans