class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []
        path = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                result.append(path.copy())
                return
            # Prune: stop when too few numbers remain to reach length k.
            remaining_needed = k - len(path)
            last_start = n - remaining_needed + 1
            for num in range(start, last_start + 1):
                path.append(num)
                backtrack(num + 1)
                path.pop()

        backtrack(1)
        return result