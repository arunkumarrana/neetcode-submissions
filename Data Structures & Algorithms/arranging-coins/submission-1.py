class Solution:
    def arrangeCoins(self, n: int) -> int:
        ans = 0
        curr = 1
        while n>0:
            if n-curr>=0:
                ans+=1
            n-=curr
            curr+=1
        return ans
