class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        ans = 1
        curr_incr = 1
        curr_decr = 1
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                curr_incr += 1
                curr_decr = 1
            elif nums[i]<nums[i-1]:
                curr_incr = 1
                curr_decr+=1
            else:
                curr_incr = 1
                curr_decr = 1
            ans = max([ans,curr_incr,curr_decr])

        return ans
