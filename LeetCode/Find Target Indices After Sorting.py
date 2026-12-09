class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        list=[]
        for i in range (0,len(nums)):
            if nums[i]==target:
                list.append(i)
        return list
        
