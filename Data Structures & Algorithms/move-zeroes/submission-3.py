class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        i,j = -1,-1
        
        for k in range(len(nums)):
            if nums[k] == 0 and i==-1:
                i = k
            if nums[k] != 0 and j==-1:
                j = k
            if i!=-1 and j!=-1:
                break
        #print(i,j)
        if i==-1 or j==-1:
            return nums
        if i>j:i,j=j,i
        while i<len(nums) and j<len(nums):
            nums[i],nums[j] = nums[j],nums[i]
            while i<len(nums) and nums[i] != 0:
                i+=1
            while j<len(nums) and nums[j] == 0:
                j+=1
