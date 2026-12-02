class Solution:
    def checkString(self, s: str) -> bool:
        seen_b = False
        valid = True
        for i in s:
            if i == 'b':
                seen_b = True
            elif i == 'a' and seen_b:
                valid = False
                break
        return valid