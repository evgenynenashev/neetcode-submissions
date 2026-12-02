from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()

        for n in nums:
            if n in s:
                return "true"
            else:
                s.add(n)
        
        return "false"
        # cnt = Counter(nums)
        # for c in cnt:
        #     if cnt[c] > 1:
        #         return "true"

        # return "false"


         