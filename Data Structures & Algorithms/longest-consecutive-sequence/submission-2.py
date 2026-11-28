class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = sorted(nums)
        print(numbers)
        if numbers == []:return 0
        mi = numbers[0]
        ans = 1
        t = 1
        for i in range(1,len(numbers)):
            if numbers[i] == numbers[i-1]:
                continue
            elif numbers[i] == numbers[i-1]+1:
                t+=1
                ans = max(ans,t)
            else:
                t=1
        return ans 
        

            