class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        missing_numbers = sorted(set(range(1, len(nums) + 1)) - set(nums))
        return missing_numbers