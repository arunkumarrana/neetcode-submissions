class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for ch in s:
            if ch == '(' or ch == '{' or ch == '[':
                st.append(ch)
            elif ch == ')':
                if st == []:return False
                if st[-1]!='(':
                    return False
                else:
                    st.pop()
            elif ch == '}':
                if st == []:return False
                if st[-1]!='{':
                    return False
                else:
                    st.pop()
            elif ch == ']':
                if st == []:return False
                if st[-1]!='[':
                    return False
                else:
                    st.pop()
        return st==[]