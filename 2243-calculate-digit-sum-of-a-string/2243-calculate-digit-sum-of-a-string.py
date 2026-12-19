class Solution:
    def digitSum(self, s: str, k: int) -> str:
        res = ''

        while len(s) > k:
            for i in range(0, len(s), k):
                res += str(sum(map(int,s[i:i+k])))

            s = res
            res = ''
        
        return s