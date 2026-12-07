class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        min_capacity = float('inf')
        result = -1

        for i in range(len(capacity)):
            if capacity[i] >= itemSize:
                if capacity[i] < min_capacity:
                    min_capacity = capacity[i]
                    result = i

        return result
        
