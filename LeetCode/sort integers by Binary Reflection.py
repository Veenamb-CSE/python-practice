class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        def reflection(n):
            binary = bin(n)[2:]
            reverse = binary[::-1]
            return int(reverse, 2)

        return sorted(nums, key=lambda x: (reflection(x), x))
        
