class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        d={}
        for i in word1:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        a={}
        for i in word2:
            if i in a:
                a[i]+=1
            else:
                a[i]=1
        for i in set(word1+word2):
            if abs(d.get(i,0)-a.get(i,0))>3:
                return False
                break
        return True
     
        