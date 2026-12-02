from collections import Counter
class Solution:
    
    def hasDuplicate(self, nums: List[int]) -> bool:
        def v1(nums: List[int]) -> bool:
            cnt = Counter(nums)
            for c in cnt:
                if cnt[c] > 1:
                    return True

            return False
    
        def v2(nums: List[int]) -> bool:
            s = set()

            for n in nums:
                if n in s:
                    return True
                else:
                    s.add(n)
            
            return False

        def v3(nums:List[int]) -> bool:
            d = {}

            for i in range(len(nums)):
                if d.get(nums[i], 0) > 0:
                    return True
                else:
                    d[nums[i]] = 1
            return False

        # return v1(nums)
        # return v2(nums)
        return v3(nums)



         