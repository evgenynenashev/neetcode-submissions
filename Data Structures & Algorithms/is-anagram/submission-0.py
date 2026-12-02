from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sCnt = Counter(s)
        tCnt = Counter(t)

        if sCnt == tCnt:
            return True
        else:
            return False

        