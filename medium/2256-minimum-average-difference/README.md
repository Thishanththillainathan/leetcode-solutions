# Minimum Average Difference

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a **0-indexed** integer array `nums` of length `n`.

The **average difference** of the index `i` is the **absolute** **difference** between the average of the **first** `i + 1` elements of `nums` and the average of the **last** `n - i - 1` elements. Both averages should be **rounded down** to the nearest integer.

Return* the index with the **minimum average difference***. If there are multiple such indices, return the **smallest** one.

**Note:**

- The absolute difference of two numbers is the absolute value of their difference.
- The average of n elements is the sum of the n elements divided (integer division) by n.
- The average of 0 elements is considered to be 0.

 

Original
Python3
**Example 1:**

```
Input: nums = [2,5,3,9,5,3]
Output: 3
Explanation:
- The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 / 1 - 25 / 5| = |2 - 5| = 3.
- The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7 / 2 - 20 / 4| = |3 - 5| = 2.
- The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| = |10 / 3 - 17 / 3| = |3 - 5| = 2.
- The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| = |19 / 4 - 8 / 2| = |4 - 4| = 0.
- The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24 / 5 - 3 / 1| = |4 - 3| = 1.
- The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27 / 6 - 0| = |4 - 0| = 4.
The average difference of index 3 is the minimum average difference so return 3.

```

**Example 2:**

```
Input: nums = [0]
Output: 0
Explanation:
The only index is 0 so return 0.
The average difference of index 0 is: |0 / 1 - 0| = |0 - 0| = 0.

```

 

**Constraints:**

- 1 <= nums.length <= 105
- 0 <= nums[i] <= 105

## Solution

**Language:** Python  
**Runtime:** 67 ms (beats 98.80%)  
**Memory:** 30.7 MB (beats 40.72%)  
**Submitted:** 2026-12-08T07:05:56.154Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-average-difference/)