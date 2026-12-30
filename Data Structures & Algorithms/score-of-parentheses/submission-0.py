class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        def dfs(l, r):
            res = bal = 0
            start = l
            for i in range(l, r):
                if s[i] == '(':
                    bal += 1
                else:
                    bal -= 1
                if bal == 0:
                    if i - start == 1:
                        res += 1
                    else:
                        res += 2 * dfs(start + 1, i)
                    start = i + 1
            return res

        return dfs(0, len(s))