from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        return sorted(s) == sorted(t)

        return Counter(s) == Counter(t)

        sCnt = Counter(s)
        tCnt = Counter(t)

        if sCnt == tCnt:
            return True
        else:
            return False

        