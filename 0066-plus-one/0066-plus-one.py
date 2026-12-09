class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        number = 0 #123
        for i in digits:
            number = number * 10 + i
        number+=1
        result = []
        for i in str(number):
            result.append(int(i))
        return result