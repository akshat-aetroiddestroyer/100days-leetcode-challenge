class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        most=0
        for i in sentences:
            word=len(i.split())
            if word>most:
                most=word        
        return most