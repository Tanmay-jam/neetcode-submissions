class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        for c in s1:
            freq[c] = 1 + freq.get(c, 0)
        
        n = len(s1)
        for i in range(len(s2)-n+1):
            temp={}
            for j in range(i,i+n):
                temp[s2[j]]= 1 + temp.get(s2[j],0)
            if temp==freq:
                return True
        return False