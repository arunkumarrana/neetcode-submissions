class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c1 = Counter(s)
        c2 = Counter(t)

        for k,v in c1.items():
            if k not in c2:
                return False
            elif c2[k] != c1[k]:
                return False

        for k,v in c2.items():
            if k not in c2:
                return False
            elif c2[k] != c1[k]:
                return False
        
        return True