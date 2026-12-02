from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def v1(s: str, t: str) -> bool:
            sCnt, tCnt = {}, {}

            # strings should be equal length
            if len(s) != len(t):
                return False

            # strings ARE equal length, can iterate over one of them
            for i in range(len(s)):
                sCnt[s[i]] = 1 + sCnt.get(s[i],0)
                tCnt[t[i]] = 1 + tCnt.get(t[i],0)
            
            return sCnt == tCnt
        
        def v2(s: str, t: str) -> bool:
            return sorted(s) == sorted(t)
        
        def v3(s: str, t: str) -> bool:
            return Counter(s) == Counter(t)

        return v1(s,t)
        # return v2(s,t)
        # return v3(s,t)


        