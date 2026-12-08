class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest_sum = 0
        for i in accounts:
            account_sum = sum(i)
            if account_sum > highest_sum:
                highest_sum = account_sum
        return highest_sum