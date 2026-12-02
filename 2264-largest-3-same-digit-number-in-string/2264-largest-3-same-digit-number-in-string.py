class Solution:
    def largestGoodInteger(self, num: str) -> str:
        good=''
        for i in range(len(num)-2):
            if num[i]==num[i+1]==num[i+2]:
                digit=num[i:i+3]
                if digit>good:
                    good=digit
        return good
