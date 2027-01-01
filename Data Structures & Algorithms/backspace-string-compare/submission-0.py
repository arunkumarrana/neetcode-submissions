class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        i = 0

        def result_str(s):
            st = []
            for ch in s:
                if ch == '#':
                    if st:st.pop()
                else:
                    st.append(ch)
            return ''.join(st) if st else ''
        
        res1 = result_str(s)
        res2 = result_str(t)

        return res1==res2

