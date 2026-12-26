class Solution:
    def maxDifference(self, s: str) -> int:
        c = Counter(s)
        odd_max = 0
        odd_min = float('inf')
        even_max = 0
        even_min = float('inf')
        for k,v in c.items():
            if v%2==1:
                odd_max = max(odd_max,v)
                odd_min = min(odd_min,v)
            elif v%2==0:
                even_max = max(even_max,v)
                even_min = min(even_min,v)
        
        return odd_max-even_min
        