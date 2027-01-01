class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        nums.sort()
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = 0
            k = n-1
            while j<k:
                if i==k or nums[i]+nums[j]+nums[k] > 0:
                    k-=1
                elif i==j or nums[i]+nums[j]+nums[k] < 0:
                    j+=1
                elif nums[i] + nums[j] + nums[k] == 0:
                    triplet = sorted([nums[i], nums[j], nums[k]])
                    if triplet not in ans:
                        ans.append(triplet)
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
        return ans