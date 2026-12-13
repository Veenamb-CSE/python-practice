class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        list=[]
        for i in range(0,len(s)):
            list.append(s[i])
        for i in range(0,len(list)):
            if list[i] ==list[len(list)-i-1]:
                return i
        return -1
        
