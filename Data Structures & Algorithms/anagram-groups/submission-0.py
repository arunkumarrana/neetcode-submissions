class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        ans = []
        for st in strs:
            k = ''.join(sorted(st))
            d[k].append(st)
        for k,v in d.items():
            ans.append(v)
        return ans
