class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sSet = {}
        tSet = {}
        if len(s) != len(t):
            return False
        for index in s:
            if index in sSet:
                sSet[index] += 1
            else: 
                sSet[index] = 1
        for index in t:
            if index in tSet:
                tSet[index] += 1
            else: 
                tSet[index] = 1
        return sSet == tSet