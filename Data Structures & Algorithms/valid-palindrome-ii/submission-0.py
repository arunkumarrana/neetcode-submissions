class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s==s[::-1]:return True
        i=0;j=len(s)-1
        tmp1 = ''
        tmp2=''
        while i<j:
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                tmp1 = s[i+1:j+1]
                tmp2 = s[i:j]
                break
        return (tmp1[::-1] == tmp1) or (tmp2[::-1] == tmp2)
