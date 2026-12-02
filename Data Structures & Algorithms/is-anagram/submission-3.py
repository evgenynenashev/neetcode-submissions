from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sCnt, tCnt = {}, {}

        # strings should be equal length
        if len(s) != len(t):
            return False

        # strings ARE equal length, can iterate over one of them
        for i in range(len(s)):
            sCnt[s[i]] = 1 + sCnt.get(s[i],0)
            tCnt[t[i]] = 1 + tCnt.get(t[i],0)
        
        return sCnt == tCnt




        return sorted(s) == sorted(t)

        return Counter(s) == Counter(t)

        sCnt = Counter(s)
        tCnt = Counter(t)

        if sCnt == tCnt:
            return True
        else:
            return False

        