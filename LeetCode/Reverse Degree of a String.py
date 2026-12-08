class Solution:
    def reverseDegree(self, s: str) -> int:
        positions = [123-ord(ch.lower())  for ch in s if ch.isalpha()]
        count=0
        print(positions)
        for ch in range(0,len(positions)):
            count+=(positions[ch]*(ch+1))
        return count
        
