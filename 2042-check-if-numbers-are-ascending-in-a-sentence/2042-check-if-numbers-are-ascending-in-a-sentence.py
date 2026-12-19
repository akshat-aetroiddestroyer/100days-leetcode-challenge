class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        a=s.split()
        b=[]
        for i in a:
            if i.isdigit():
                b.append(i)
        if b == sorted(b, key=int) and len(b)==len(set(b)):
            return True
        else:
            return False
