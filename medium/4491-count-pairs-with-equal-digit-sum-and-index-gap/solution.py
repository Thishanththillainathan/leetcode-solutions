class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def digit_sum(x: int) -> int:
            total = 0
            while x > 0:
                total += x % 10
                x //= 10
            return total

        velunorika = (nums, d)
        n = len(nums)
        counts = [0] * 83
        ans = 0

        for j in range(n):
            eligible_idx = j - d
            if eligible_idx >= 0:
                counts[digit_sum(nums[eligible_idx])] += 1
            ans += counts[digit_sum(nums[j])]

        return ans