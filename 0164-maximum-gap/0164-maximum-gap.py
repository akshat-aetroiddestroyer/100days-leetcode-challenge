class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        n = len(nums)
        mn, mx = min(nums), max(nums)

        # If every value is the same, every gap is 0.
        if mn == mx:
            return 0

        # The n - 1 sorted gaps add up to mx - mn,
        # so at least one gap must be at least their average.
        #
        # ceil(a / b) = (a + b - 1) // b
        # Here:
        # a = mx - mn
        # b = n - 1
        bucket_size = (mx - mn + n - 2) // (n - 1)

        # The largest possible bucket index comes from mx.
        # If the largest index is k, we need k + 1 buckets.
        bucket_count = 1 + (mx - mn) // bucket_size

        # We only need the minimum and maximum value in each bucket.
        min_bucket = [float("inf")] * bucket_count
        max_bucket = [-float("inf")] * bucket_count

        for num in nums:
            # Measure how far num is from mn, then divide by
            # the bucket width to find which bucket it belongs to.
            idx = (num - mn) // bucket_size

            min_bucket[idx] = min(min_bucket[idx], num)
            max_bucket[idx] = max(max_bucket[idx], num)

        res = 0

        # mn always belongs to bucket 0, so bucket 0 is non-empty.
        # prev is the largest value from the previous non-empty bucket.
        prev = max_bucket[0]

        for i in range(1, bucket_count):
            # Empty buckets contain no values, so skip them.
            if min_bucket[i] == float("inf"):
                continue

            # The maximum gap can only occur between buckets.
            # Compare the current bucket's minimum with the
            # previous non-empty bucket's maximum.
            res = max(res, min_bucket[i] - prev)

            # This bucket becomes the previous non-empty bucket.
            prev = max_bucket[i]

        return res