class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d = defaultdict(int)
        for ch in text:
            d[ch] += 1
        ans = float('inf')
        for ch in "balloon":
            if ch=='l' or ch=='o':
                ans = min(ans,d[ch]//2)
            else:
                ans = min(ans,d[ch])
        return ans