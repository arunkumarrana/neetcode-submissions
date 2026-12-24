class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        n = len(words)
        ans = []
        for i in range(n):
            for j in range(n):
                print(words[i],words[j])
                if i!=j and (words[i] in words[j]):
                    if words[i] not in ans:
                        ans.append(words[i])
        return ans
        