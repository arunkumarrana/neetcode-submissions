class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        s = defaultdict()
        lst = [0]*len(nums)
        ans = []
        for num in nums:
            lst[num-1] = 1
        for i in range(len(nums)):
            if lst[i]==0:
                ans.append(i+1)
        return ans 

