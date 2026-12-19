class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        
        ans = [[1]]

        for i in range(1,numRows):
            tmp = [1]
            j = 0
            t = ans[-1]
            for j in range(1,len(t)):
                tmp.append(t[j]+t[j-1])
            tmp.append(1)
            ans.append(tmp)

        return ans