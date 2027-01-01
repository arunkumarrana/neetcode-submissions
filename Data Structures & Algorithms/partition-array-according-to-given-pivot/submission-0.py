class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        
        arr1 = []
        arr2 = []

        t = 0
        
        for num in nums:
            if num==pivot:
                t+=1
            elif num>pivot:
                arr1.append(num)
            else:
                arr2.append(num)

        return arr2 + [pivot]*t + arr1