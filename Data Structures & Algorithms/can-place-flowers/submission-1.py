class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        prev = 0
        ans = 0
        m = len(flowerbed)
        flowerbed.append(0)
        for i in range(m):
            if flowerbed[i]==0 and prev==0 and flowerbed[i+1]==0:
                ans+=1
                prev=1
            elif flowerbed[i]==0:
                prev=0
            elif flowerbed[i]==1:
                prev=1
        return ans>=n