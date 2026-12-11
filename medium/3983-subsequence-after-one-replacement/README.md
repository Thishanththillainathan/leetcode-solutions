# Subsequence After One Replacement

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose **at most** one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

 

Original
Python3
**Example 1:**

**Input:** s = "cat", t = "chat"

**Output:** true

**Explanation:**

- Replace s[1] from 'a' to 'h'. The resulting string is "cht".
- "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

**Example 2:**

**Input:** s = "plane", t = "apple"

**Output:** false

**Explanation:**

- The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
- Even after replacing any one character in s, it is impossible to make s a subsequence of t.

 

**Constraints:**

- 1 <= s.length, t.length <= 105
- s and t consist only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 165 ms (beats 86.99%)  
**Memory:** 20 MB (beats 85.37%)  
**Submitted:** 2026-12-11T10:25:42.378Z  

```py
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        a = 0  # matched prefix length with 0 replacements
        b = 0  # matched prefix length with <= 1 replacement

        for ch in t:
            matched_b = b + 1 if (b < n and ch == s[b]) else b
            b = max(a + 1, matched_b)
            if a < n and ch == s[a]:
                a += 1

        return b >= n
```

---

[View on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/)