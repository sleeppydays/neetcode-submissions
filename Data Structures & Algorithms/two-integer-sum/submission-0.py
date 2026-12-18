class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        num_to_index = {}
        for i in range(n):
            c = target - nums[i]
            if c in num_to_index:
                return [num_to_index[c], i]
            num_to_index[nums[i]] = i
        return []