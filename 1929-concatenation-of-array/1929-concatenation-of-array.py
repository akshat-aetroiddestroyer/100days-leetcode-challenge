class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        visited=[]
        for i in nums:
            visited.append(i)
        for i in nums:
            visited.append(i)
        return visited