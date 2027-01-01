class Solution:
    def reverseWords(self, s: str) -> str:
        ans = []
        s = s.split(' ')
        for st in s:
            ans.append(st[::-1])
        return ' '.join(ans)
