class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        count = Counter(word)
        ans = 0
        for i in range(len(limits)):
            ans += min(count[chars[i]], limits[i])
        return ans