class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dd = set(nums)
        if len(dd) == len(nums):
            return False
        else:
            return True
    
    def hasDuplicatev3(self, nums: List[int]) -> bool:
        dd = set()
        for n in nums:
            if n in dd:
                return True
            else:
                dd.add(n)
        return False

    def hasDuplicatev2(self, nums: List[int]) -> bool:
        dd = defaultdict(list)
        for n in nums:
            if n in dd:
                return True
            else:
                 dd[n]
        return False


        