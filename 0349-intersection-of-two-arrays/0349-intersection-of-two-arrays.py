class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        visited=[]
        for i in set(nums1):
            if i in set(nums2):
                visited.append(i)
        return visited