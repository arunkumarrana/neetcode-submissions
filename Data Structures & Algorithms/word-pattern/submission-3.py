class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        lst = s.split(' ')
        if len(lst)!=len(pattern):
            return False
        m = defaultdict(str)
        m1 = defaultdict(str)
        i = 0
        for ch in pattern:
            if ch not in m and lst[i] not in m1:
                m[ch] = lst[i]
                m1[lst[i]] = m[ch]
            elif m[ch]!=lst[i] or m1[lst[i]]!=m[ch]:
                return False
            i+=1
        return True
