class Solution:
    def compress(self, chars: List[str]) -> int: 
        s = ""
        prev = chars[0]
        t = 1
        for i in range(1,len(chars)):
            if chars[i] == prev:
                t+=1
            else:
                if t==1: 
                    s+=prev
                else:
                    s+=prev+str(t)
                t = 1
            prev = chars[i]
        if t==1:
            s+=prev
        else:
            s+=prev+str(t)
        chars[:] = list(s)
        print(chars)
        return len(s)
                