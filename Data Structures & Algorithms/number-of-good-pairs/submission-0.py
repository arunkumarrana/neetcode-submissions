import math

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        c = Counter(nums)
        ans = 0
        for _, v in c.items():
            ans += math.comb(v, 2)
        return ans