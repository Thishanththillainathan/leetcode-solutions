# Longest Arithmetic Sequence After Changing At Most One Element

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`.

A subarray is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

 

Original
Python3
**Example 1:**

**Input:** nums = [9,7,5,10,1]

**Output:** 5

**Explanation:**

- Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
- Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.

**Example 2:**

**Input:** nums = [1,2,6,7]

**Output:** 3

**Explanation:**

- Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
- Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.

 

**Constraints:**

- 4 <= nums.length <= 105
- 1 <= nums[i] <= 105

## Solution

**Language:** Python  
**Runtime:** 1078 ms (beats 24.85%)  
**Memory:** 39.1 MB (beats 11.24%)  
**Submitted:** 2026-12-17T05:02:35.024Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)