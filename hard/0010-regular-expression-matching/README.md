# Regular Expression Matching

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an input string `s` and a pattern `p`, implement regular expression matching with support for `'.'` and `'*'` where:

- '.' Matches any single character.​​​​
- '*' Matches zero or more of the preceding element.

Return a boolean indicating whether the matching covers the entire input string (not partial).

 

Original
Python3
**Example 1:**

```
Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".

```

**Example 2:**

```
Input: s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. Therefore, by repeating 'a' once, it becomes "aa".

```

**Example 3:**

```
Input: s = "ab", p = ".*"
Output: true
Explanation: ".*" means "zero or more (*) of any character (.)".

```

 

**Constraints:**

- 1 <= s.length <= 20
- 1 <= p.length <= 20
- s contains only lowercase English letters.
- p contains only lowercase English letters, '.', and '*'.
- It is guaranteed for each appearance of the character '*', there will be a previous valid character to match.

## Solution

**Language:** Python  
**Runtime:** 5 ms (beats 79.37%)  
**Memory:** 20.7 MB (beats 13.82%)  
**Submitted:** 2026-12-08T07:00:43.814Z  

```py
from functools import lru_cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        @lru_cache(None)
        def dp(i: int, j: int) -> bool:
            if j == n:
                return i == m

            first_match = i < m and (p[j] == s[i] or p[j] == ".")

            if j + 1 < n and p[j + 1] == "*":
                # 0 occurrences of p[j]*  OR  1+ occurrences if current char matches
                return dp(i, j + 2) or (first_match and dp(i + 1, j))

            return first_match and dp(i + 1, j + 1)

        return dp(0, 0)
```

---

[View on LeetCode](https://leetcode.com/problems/regular-expression-matching/)