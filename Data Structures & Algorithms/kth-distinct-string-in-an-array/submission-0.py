class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        d=Counter(arr)
        for ch in arr:
            if d[ch]==1:
                k-=1
            if k==0: return ch
        return ''