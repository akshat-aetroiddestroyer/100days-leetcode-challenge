class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        n = len(nums)
        m = max(nums)+1
        dp = [[0]*m for i in range(n)]
        for j in range(m):
            if j >= 1 and j <= nums[0]:
                dp[0][j] = 1
            else:
                dp[0][j] = 0
        mod = (10**9)+7
        for i in range(1, n):
            for j in range(1, nums[i]+1):
                left = dp[i-1][j-1]
                middle = dp[i-1][j]
                if j+1 < m:
                    right = dp[i-1][j+1]
                else:
                    right = 0
                dp[i][j] = (left+middle+right)%mod
        return sum(dp[-1])%mod