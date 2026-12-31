class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}

        for index, num in enumerate(nums):
            diff = target - num

            if num in pairs:
                return [pairs[num], index]
            pairs[diff] = index