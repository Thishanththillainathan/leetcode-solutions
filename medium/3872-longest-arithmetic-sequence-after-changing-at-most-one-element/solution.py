from typing import List, Optional


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: length of arithmetic subarray ending at i
        # left_diff[i]: common difference of that subarray (None if length == 1)
        left_len = [1] * n
        left_diff: List[Optional[int]] = [None] * n

        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if left_diff[i - 1] == d:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2
            left_diff[i] = d

        # right_len[i]: length of arithmetic subarray starting at i
        # right_diff[i]: common difference of that subarray (None if length == 1)
        right_len = [1] * n
        right_diff: List[Optional[int]] = [None] * n

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if right_diff[i + 1] == d:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2
            right_diff[i] = d

        ans = max(max(left_len), max(right_len))

        for i in range(n):
            # Extend a single neighbor by 1 using a replacement at i
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right_len[i + 1] + 1)

            # Bridge i - 1 and i + 1 by replacing nums[i]
            if 0 < i < n - 1:
                two_d = nums[i + 1] - nums[i - 1]
                if two_d % 2 == 0:
                    d = two_d // 2

                    if i - 1 > 0 and left_diff[i - 1] == d:
                        l_cnt = left_len[i - 1] + 1  # +1 for nums[i]
                    else:
                        l_cnt = 2  # nums[i - 1], nums[i]

                    if i + 1 < n - 1 and right_diff[i + 1] == d:
                        r_cnt = right_len[i + 1] + 1  # +1 for nums[i]
                    else:
                        r_cnt = 2  # nums[i], nums[i + 1]

                    # Both l_cnt and r_cnt count the single replaced element nums[i]
                    ans = max(ans, l_cnt + r_cnt - 1)

        return ans