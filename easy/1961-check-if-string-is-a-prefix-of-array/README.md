# Check If String Is a Prefix of Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` and an array of strings `words`, determine whether `s` is a **prefix string** of `words`.

A string `s` is a **prefix string** of `words` if `s` can be made by concatenating the first `k` strings in `words` for some **positive** `k` no larger than `words.length`.

Return `true`* if *`s`* is a **prefix string** of *`words`*, or *`false`* otherwise*.

 

Original
Python3
**Example 1:**

```
Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.

```

**Example 2:**

```
Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]
Output: false
Explanation:
It is impossible to make s using a prefix of arr.
```

 

**Constraints:**

- 1 <= words.length <= 100
- 1 <= words[i].length <= 20
- 1 <= s.length <= 1000
- words[i] and s consist of only lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 23.19%)  
**Submitted:** 2026-12-19T13:36:39.350Z  

```py

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        result = ""

        for word in words:
            result += word

            if result == s:
                return True

            if len(result) >= len(s):
                return False

        return False

```

---

[View on LeetCode](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/)