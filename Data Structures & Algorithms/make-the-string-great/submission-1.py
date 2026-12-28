class Solution:
    def makeGood(self, s: str) -> str:
        st = []
        for ch in s:
            if ch.isupper():
                if st and ch.lower()==st[-1]:
                    st.pop()
                else:
                    st.append(ch)
            else:
                if st and ch.upper()==st[-1]:
                    st.pop()
                else:
                    st.append(ch)
        return "".join(st)
