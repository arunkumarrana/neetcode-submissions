class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        slow = 0
        prev = nums[0]
        for fast in range(1,len(nums)):
            if nums[fast] == prev:
                continue
            else:
                slow += 1
                nums[slow] = nums[fast]
                prev = nums[fast]
        return slow+1