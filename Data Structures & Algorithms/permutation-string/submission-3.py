from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        mp1=defaultdict(int)
        mp2=defaultdict(int)
        for ch in s1:
            mp1[ch]+=1
        s1len=len(s1)
        s2len=len(s2)
        l=r=0
        if s1len>s2len:
            return False
        for r in range(s1len):
            mp2[s2[r]]+=1
        
        while r<s2len-1:
            if mp1==mp2:
                return True
            mp2[s2[l]]-=1
            if mp2[s2[l]] == 0:
                del mp2[s2[l]]
            l+=1
            r+=1
            mp2[s2[r]]+=1

        return mp1==mp2


        