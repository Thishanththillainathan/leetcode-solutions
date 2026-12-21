# Check if an Original String Exists Given Two Encoded Strings

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

An original string, consisting of lowercase English letters, can be encoded by the following steps:

- Arbitrarily split it into a sequence of some number of non-empty substrings.
- Arbitrarily choose some elements (possibly none) of the sequence, and replace each with its length (as a numeric string).
- Concatenate the sequence as the encoded string.

For example, **one way** to encode an original string `"abcdefghijklmnop"` might be:

- Split it as a sequence: ["ab", "cdefghijklmn", "o", "p"].
- Choose the second and third elements to be replaced by their lengths, respectively. The sequence becomes ["ab", "12", "1", "p"].
- Concatenate the elements of the sequence to get the encoded string: "ab121p".

Given two encoded strings `s1` and `s2`, consisting of lowercase English letters and digits `1-9` (inclusive), return `true`* if there exists an original string that could be encoded as **both** *`s1`* and *`s2`*. Otherwise, return *`false`.

**Note**: The test cases are generated such that the number of consecutive digits in `s1` and `s2` does not exceed `3`.

 

Original
Python3
**Example 1:**

```
Input: s1 = "internationalization", s2 = "i18n"
Output: true
Explanation: It is possible that "internationalization" was the original string.
- "internationalization" 
  -> Split:       ["internationalization"]
  -> Do not replace any element
  -> Concatenate:  "internationalization", which is s1.
- "internationalization"
  -> Split:       ["i", "nternationalizatio", "n"]
  -> Replace:     ["i", "18",                 "n"]
  -> Concatenate:  "i18n", which is s2

```

**Example 2:**

```
Input: s1 = "l123e", s2 = "44"
Output: true
Explanation: It is possible that "leetcode" was the original string.
- "leetcode" 
  -> Split:      ["l", "e", "et", "cod", "e"]
  -> Replace:    ["l", "1", "2",  "3",   "e"]
  -> Concatenate: "l123e", which is s1.
- "leetcode" 
  -> Split:      ["leet", "code"]
  -> Replace:    ["4",    "4"]
  -> Concatenate: "44", which is s2.

```

**Example 3:**

```
Input: s1 = "a5b", s2 = "c5b"
Output: false
Explanation: It is impossible.
- The original string encoded as s1 must start with the letter 'a'.
- The original string encoded as s2 must start with the letter 'c'.

```

 

**Constraints:**

- 1 <= s1.length, s2.length <= 40
- s1 and s2 consist of digits 1-9 (inclusive), and lowercase English letters only.
- The number of consecutive digits in s1 and s2 does not exceed 3.

## Solution

**Language:** Python  
**Runtime:** 647 ms (beats 23.71%)  
**Memory:** 99.8 MB (beats 26.48%)  
**Submitted:** 2026-12-21T07:59:29.299Z  

```py
from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def lengths_at(s: str, idx: int):
            res = []
            i = idx
            while i < len(s) and s[i].isdigit():
                i += 1
            seg = s[idx:i]
            m = len(seg)
            # Full segment
            res.append((int(seg), i))
            # Split into two parts (handles up to 3 digits cleanly)
            for cut in range(1, m):
                left = int(seg[:cut])
                right_seg = seg[cut:]
                res.append((left + int(right_seg), i))
                if len(right_seg) == 2:
                    res.append((left + int(right_seg[0]) + int(right_seg[1]), i))
            # Deduplicate lengths while keeping the end index
            seen = {}
            for val, end in res:
                seen[val] = end
            return list(seen.items())

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if diff > 0:
                if j == n2:
                    return False
                if s2[j].isdigit():
                    return any(dp(i, end, diff - val) for val, end in lengths_at(s2, j))
                return dp(i, j + 1, diff - 1)

            if diff < 0:
                if i == n1:
                    return False
                if s1[i].isdigit():
                    return any(dp(end, j, diff + val) for val, end in lengths_at(s1, i))
                return dp(i + 1, j, diff + 1)

            # diff == 0
            if i < n1 and s1[i].isdigit():
                return any(dp(end, j, val) for val, end in lengths_at(s1, i))
            if j < n2 and s2[j].isdigit():
                return any(dp(i, end, -val) for val, end in lengths_at(s2, j))
            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dp(i + 1, j + 1, 0)
            return False

        return dp(0, 0, 0)
```

---

[View on LeetCode](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)