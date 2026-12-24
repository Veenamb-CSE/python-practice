class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        list=[]
        count=0
        for i in range(0,len(nums)):
            list.append(nums[i]%3)
        for i in range(0,len(list)):
            if list[i]<3 and list[i]>0:
                count+=1
        return count
        
