class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = ''
        for ch in s:
            if ch.isalnum():
                if ch.isalpha():
                    st+=ch.lower()
                else:
                    st+=ch
        print(st)
        return st==st[::-1]