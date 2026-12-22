class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        a=[]
        if len(s)==len(goal):
            for i in  range(len(s)):
                if goal[i]==s[0]:
                    a.append(goal[i:]+goal[:i])
            if s in a:
                return True
            return False 
        else:
            return False