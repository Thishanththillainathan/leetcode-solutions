# Reverse Integer

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a signed 32-bit integer `x`, return `x`* with its digits reversed*. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-231, 231 - 1]`, then return `0`.

**Assume the environment does not allow you to store 64-bit integers (signed or unsigned).**

 

Original
Python3
**Example 1:**

```
Input: x = 123
Output: 321

```

**Example 2:**

```
Input: x = -123
Output: -321

```

**Example 3:**

```
Input: x = 120
Output: 21

```

 

**Constraints:**

- -231 <= x <= 231 - 1

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 10.02%)  
**Memory:** 19.1 MB (beats 86.57%)  
**Submitted:** 2026-12-08T07:01:19.377Z  

```py
class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -(2**31)      # -2147483648
        INT_MAX = (2**31) - 1    #  2147483647

        rev = 0
        while x != 0:
            next_x = int(x / 10)
            digit = x - next_x * 10
            x = next_x

            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0
            if rev < int(INT_MIN / 10) or (rev == int(INT_MIN / 10) and digit < -8):
                return 0

            rev = rev * 10 + digit

        return rev
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-integer/)