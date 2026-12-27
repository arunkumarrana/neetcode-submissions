class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        n = len(nums2)

        ans = []

        for num in nums1:
            i = nums2.index(num)
            curr_max = -1
            for j in range(i,len(nums2)):
                if nums2[j]>num:
                    curr_max = nums2[j]
                    break
            ans.append(curr_max)
        
        return ans
