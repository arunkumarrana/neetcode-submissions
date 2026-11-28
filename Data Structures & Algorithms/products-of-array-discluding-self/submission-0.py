class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        total = 1
        zero=0
        for num in nums:
            if num!=0:
                total*=num
            else:
                zero+=1
            if zero>1:return [0]*len(nums)
        for num in nums:
            if num==0:
                ans.append(total)
            elif zero==1:
                ans.append(0)
            else:
                ans.append(total//num)
        return ans