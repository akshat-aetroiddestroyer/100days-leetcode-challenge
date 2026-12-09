class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        square=[]
        for i in nums:
            square.append(i**2)
        return sorted(square)