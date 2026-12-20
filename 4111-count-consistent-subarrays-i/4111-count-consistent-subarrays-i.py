class Solution:
    def countConsistent(self, nums: list[int]) -> int:
 
        ans = len(nums)

        for i, lft in enumerate(nums):
            mnVal = btAnd = lft

            for rgt in nums[i + 1:]:
                if rgt < mnVal: mnVal = rgt
                btAnd &= rgt
                ans += (mnVal == btAnd)

        return ans        