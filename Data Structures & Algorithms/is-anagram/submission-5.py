class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = defaultdict(int)
        td = defaultdict(int)
        for scur in s:
            sd[scur] += 1
        for tcur in t:
            td[tcur] += 1
        if sd == td:
            return True
        else:
            return False 

        