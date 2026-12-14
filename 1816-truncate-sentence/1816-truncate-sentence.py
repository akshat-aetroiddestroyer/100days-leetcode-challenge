class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        a = s.split(' ')
        b = ' '.join(a[:k])
        return str(b)