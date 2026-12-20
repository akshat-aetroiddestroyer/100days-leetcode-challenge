class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:

        ans = cnt = 1

        for lft, rgt in pairwise(nums):
            if rgt == lft: cnt += 1
            else: cnt = 1
            ans+= cnt

        return ans