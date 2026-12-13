# Q1. Longest Subsequence With Prime Differences I

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer array `nums`.

A **subsequence** of `nums` is called **good** if the difference between the **indices** of every pair of **adjacent** elements in the subsequence is a **prime number**.

In other words, if a subsequence is `[nums[i1], nums[i2], ..., nums[ik]]`, where `i1 < i2 < ... < ik`, then `ij - ij-1` must be prime for every `2 <= j <= k`.

A subsequence consisting of a single element is always considered good.

Return the length of the **longest good subsequence** of `nums`.

**Notes:**

- A subsequence is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.
- A prime number is a natural number greater than 1 with only two factors, 1 and itself.

 

Original
Python3
**Example 1:**

**Input:** nums = [5,20,11]

**Output:** 2

**Explanation:**

- One of the longest good subsequences of nums is [5, 11].
- The selected elements are at indices 0 and 2.
- The difference between their indices is 2 - 0 = 2, which is prime.
- Thus, the answer is 2.

**Example 2:**

**Input:** nums = [12,5,10,13,15,6]

**Output:** 3

**Explanation:**

- One of the longest good subsequences of nums is [12, 13, 6].
- The selected elements are at indices 0, 3, and 5.
- The differences between adjacent indices are 3 - 0 = 3 and 5 - 3 = 2, both of which are prime.
- Thus, the answer is 3.

 

**Constraints:**

- 2 <= nums.length <= 100
- 1 <= nums[i] <= 100

## Solution

**Language:** Python  
**Runtime:** 41 ms (beats 42.66%)  
**Memory:** 19 MB (beats 79.45%)  
**Submitted:** 2026-12-13T04:37:45.779Z  

```py
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        # Precompute primes up to n using Sieve of Eratosthenes
        is_prime = [False] * (n + 1)
        if n >= 2:
            sieve = [True] * (n + 1)
            sieve[0] = sieve[1] = False
            for p in range(2, int(n ** 0.5) + 1):
                if sieve[p]:
                    for multiple in range(p * p, n + 1, p):
                        sieve[multiple] = False
            is_prime = sieve

        dp = [1] * n
        ans = 1

        for i in range(n):
            for j in range(i):
                if is_prime[i - j] and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
            if dp[i] > ans:
                ans = dp[i]

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/)