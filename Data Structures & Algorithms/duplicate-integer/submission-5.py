class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dd = defaultdict(list)
        for n in nums:
            if n in dd:
                return True
            else:
                 dd[n]
        return False


        