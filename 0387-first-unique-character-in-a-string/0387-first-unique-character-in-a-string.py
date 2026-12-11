class Solution:
    def firstUniqChar(self, s: str) -> int:
        frequency = {}
        for letter in s:
            frequency[letter] = frequency.get(letter, 0) + 1
        index = -1
        for i, letter in enumerate(s):
            if frequency[letter] == 1:
                index = i
                break
        return index