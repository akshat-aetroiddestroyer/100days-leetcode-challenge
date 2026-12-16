class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        paragraph = paragraph.lower()
        for i in "!?',;.:":
                paragraph = paragraph.replace(i, " ")
        words = paragraph.split()
        banned_words = set(banned)
        d = {}
        for word in words:
                if word not in banned_words:
                    d[word] = d.get(word, 0) + 1

        most_common_word = ""
        maximum = 0
        for word, count in d.items():
                if count > maximum:
                    maximum = count
                    most_common_word = word

        return most_common_word