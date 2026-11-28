class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums) 
        ans = []
        for kk,vv in sorted(c.items(),key = lambda x: -x[1]):
            if k==0:
                return ans
            ans.append(kk)
            k-=1
        return ans
        