class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ''
        n = len(strs)
        min_len = float('inf')
        for st in strs:
            min_len = min(min_len,len(st))
        for j in range(min_len):
            reqd_ch = ''
            for i in range(n):
                if i == 0:
                    reqd_ch = strs[i][j]
                elif reqd_ch!=strs[i][j]:
                    return ans
                print(i,n,strs[i][j])
            if i==n-1:
                ans+=reqd_ch
        return ans
