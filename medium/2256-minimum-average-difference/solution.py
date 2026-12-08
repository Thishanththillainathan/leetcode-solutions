class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0

        min_diff = float("inf")
        best_idx = 0

        for i, val in enumerate(nums):
            left_sum += val
            left_count = i + 1
            left_avg = left_sum // left_count

            right_count = n - left_count
            if right_count > 0:
                right_sum = total_sum - left_sum
                right_avg = right_sum // right_count
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)

            # Strict '<' preserves the smallest index on ties
            if diff < min_diff:
                min_diff = diff
                best_idx = i
                # Average difference cannot be negative, so 0 is optimal
                if min_diff == 0:
                    return best_idx

        return best_idx