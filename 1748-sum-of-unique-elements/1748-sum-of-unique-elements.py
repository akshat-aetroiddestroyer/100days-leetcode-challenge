class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        unique = []
        for i in nums:
            if nums.count(i)==1:
                unique.append(i)
        sum=0
        for i in unique:
            sum+=i
        return sum