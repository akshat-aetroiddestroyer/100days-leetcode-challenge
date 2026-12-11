class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()
        for i in range(len(words)):
            for j in range(i + 1, len(words)):
                if int(words[i][-1]) > int(words[j][-1]):
                    words[i], words[j] = words[j], words[i]
        result = " ".join(word[:-1] for word in words)
        return result