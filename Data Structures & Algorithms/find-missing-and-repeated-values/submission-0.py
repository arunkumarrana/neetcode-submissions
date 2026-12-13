class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        m,n = len(grid),len(grid[0])
        arr = [0]*m*n
        ans =[0,0]
        for gd in grid:
            for num in gd:
                arr[num-1]+=1
        print(arr)
        for num in range(m*n+1):
            if arr[num-1]>1:
                ans[0]=num
            elif arr[num-1]==0:
                ans[1]=num
        return ans
