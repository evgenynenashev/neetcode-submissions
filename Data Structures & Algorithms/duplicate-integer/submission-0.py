from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cnt = Counter(nums)
        for c in cnt:
            if cnt[c] > 1:
                return "true"

        return "false"


         