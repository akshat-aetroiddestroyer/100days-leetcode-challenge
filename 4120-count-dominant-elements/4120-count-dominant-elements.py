class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n=len(nums)

        if n==1:
            return 1

        total=0
        for i in range(n):
            if i==0:
                if nums[i]>=nums[i+1]:
                    total+=1
            elif i==n-1:
                if nums[i-1]<=nums[i]:
                    total+=1
            else:
                avg_val=(nums[i-1]+nums[i+1])/2

                if nums[i]>=avg_val:
                    total+=1

        return total