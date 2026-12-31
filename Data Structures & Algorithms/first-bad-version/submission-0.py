# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        
        start = 0
        end = n

        while start<=end:
            m = (start+end)//2
            res = isBadVersion(m)
            if res == True:
                end = m-1
            else:
                start = m+1
        return start
            