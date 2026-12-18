class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1 = dict()
        d2 = dict()
        if s < t:
            s,t = t,s
        for x in s:
            if x in d1:
                d1[x] += 1
            else:
                d1[x] = 0
        for x in t:
            if x in d2:
                d2[x] += 1
            else:
                d2[x] = 0
        for i in s:
            if i not in d2:
                return False
            if d1[i] != d2[i]:
                return False
        return True