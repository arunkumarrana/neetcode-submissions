class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m, n = len(matrix), len(matrix[0])
        i = 0 
        j = n-1

        while i<m and j>=0:
            if i<m and j<n and matrix[i][j]==target:
                return True
            elif i<m and j<n and matrix[i][j]>target:
                j-=1
            else:
                i+=1
        return False