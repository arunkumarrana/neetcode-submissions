class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        ans = [[1]]
        for i in range(rowIndex):
            tmp = ans[-1]
            arr = [1]
            for j in range(len(tmp)-1):
                arr.append(tmp[j]+tmp[j+1])
            arr.append(1)
            ans.append(arr)
        print(ans)
        return ans[-1]