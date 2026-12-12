class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        morse = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        res_set = set()
        for word in words:
            temp = ""
            for char in word:
                temp = temp+morse[ord(char)-97]
            res_set.add(temp)
        return len(res_set)
        