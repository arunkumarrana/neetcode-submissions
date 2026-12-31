class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        ans = []
        n = len(potions)
        def search(spells,potions,num):
            l = 0 
            r = len(potions)
            while l<r:
                m = (l+r)//2
                if potions[m]*num>=success:
                    r = m
                else:
                    l = m+1
            return l

        for num in spells:
            i = search(spells,potions,num)
            ans.append(n-i)

        return ans
