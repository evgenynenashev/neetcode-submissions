class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        i = 0
        for n in nums:
            if n in d:
                return [d[n], i]
            else:
                d[target - n] = i
                i += 1 
        