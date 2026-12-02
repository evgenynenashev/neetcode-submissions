class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        def v1(nums: List[int], target: int) -> List[int]:
            for i in range(len(nums) - 1):
                for j in range(i+1, len(nums)):
                    if nums[i] + nums[j] == target:
                        return [i, j]
        
        def v2(nums: List[int], target: int) -> List[int]:
            compliments = {}

            for i in range(len(nums)):
                print(compliments)
                c = target - nums[i]
                print(c)
                if c in compliments:
                    return [compliments[c], i]
                else:
                    compliments[nums[i]] = i

        def v3(nums: List[int], target: int) -> List[int]:

            compl = {}

            for i, n in enumerate(nums):
                c = target - n
                if c in compl:
                    return [compl[c], i]
                compl[n] = i

        
        return v3(nums, target)



            
        