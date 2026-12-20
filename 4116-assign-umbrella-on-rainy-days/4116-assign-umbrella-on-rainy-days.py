class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        alice=0
        bob=0
        n=len(rain)
        a=["None"]*n
        for i in range(n):
            if rain[i]==0:
                continue
            b=(i+1<n) and (rain[i+1]==1)
            if b and alice<=bob:
                a[i]="Alice"
                alice+=1
            else:
                a[i]="Bob"
                bob+=1
        return a