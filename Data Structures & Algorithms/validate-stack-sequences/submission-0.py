class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        tmp = []
        j = 0
        for i in range(len(pushed)):
            tmp.append(pushed[i])
            while tmp and j<len(popped) and popped[j]==tmp[-1]:
                tmp.pop()
                j+=1
        return tmp == []
