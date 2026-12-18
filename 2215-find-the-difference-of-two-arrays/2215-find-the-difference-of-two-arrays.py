class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        a=[]
        for i in nums1:
            if i not in nums2 and i not in a:
                a.append(i)
        b=[]
        for i in nums2:
            if i not in nums1 and i not in b:
                b.append(i)
        c=[]
        c.append(a)
        c.append(b)
        return c