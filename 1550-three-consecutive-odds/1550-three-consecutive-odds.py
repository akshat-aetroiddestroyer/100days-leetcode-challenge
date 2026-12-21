class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        ans = []
        for i in range(len(arr) - 2):
            if arr[i] % 2 != 0 and arr[i + 1] % 2 != 0 and arr[i + 2] % 2 != 0:
                ans.extend(arr[i:i + 3])
        if len(ans)>1:
            return True
        else:
            return False