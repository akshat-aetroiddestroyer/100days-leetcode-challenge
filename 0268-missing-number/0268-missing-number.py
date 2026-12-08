class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        missing = sum(range(len(nums) + 1)) - sum(nums)

        return missing