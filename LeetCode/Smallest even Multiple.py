class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        i=0
        value=True
        while value:
            if n%2==0 and n%n==0:
                return n
                value=False
            else:
                i=i+1
                n=n*i
            

        
