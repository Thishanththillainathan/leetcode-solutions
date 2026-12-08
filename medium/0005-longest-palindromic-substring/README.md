# Longest Palindromic Substring

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s`, return *the longest* *palindromic* *substring* in `s`.

 

Original
Python3
**Example 1:**

```
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.

```

**Example 2:**

```
Input: s = "cbbd"
Output: "bb"

```

 

**Constraints:**

- 1 <= s.length <= 1000
- s consist of only digits and English letters.

## Solution

**Language:** Python  
**Runtime:** 353 ms (beats 36.03%)  
**Memory:** 19 MB (beats 86.60%)  
**Submitted:** 2026-12-08T07:01:45.112Z  

```py
class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        best_start = 0
        best_len = 1

        def expand(left: int, right: int) -> None:
            nonlocal best_start, best_len
            while left >= 0 and right < len(s) and s[left] == s[right]:
                curr_len = right - left + 1
                if curr_len > best_len:
                    best_start = left
                    best_len = curr_len
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)       # Odd-length centers
            expand(i, i + 1)   # Even-length centers

        return s[best_start : best_start + best_len]
```

---

[View on LeetCode](https://leetcode.com/problems/longest-palindromic-substring/)