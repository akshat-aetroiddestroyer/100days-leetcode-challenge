class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [-1]*n
        def solve(idx):
            if idx == n:
                return 1 
            # rule 1
            if s[idx] == '0': # this is also a stopping case. 
                return 0 
            if dp[idx] != -1:
                return dp[idx]
            one = solve(idx+1) 
            two = 0
            if idx + 1 < n:
                val = int(s[idx+1])
                if s[idx] == '1' or (s[idx] == '2' and val <= 6):
                    two = solve(idx + 2)
            dp[idx] = one + two
            return dp[idx]
        return solve(0)
            