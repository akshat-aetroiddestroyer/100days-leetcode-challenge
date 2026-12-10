class Solution:
    def reverseWords(self, s: str) -> str:
        a = s.split(' ')  
        result = []
        for i in a:
            reversed_word = i[::-1]
            result.append(reversed_word)

        return ' '.join(result)