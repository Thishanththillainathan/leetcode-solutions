# Valid Arrangement of Pairs

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given a **0-indexed** 2D integer array `pairs` where `pairs[i] = [starti, endi]`. An arrangement of `pairs` is **valid** if for every index `i` where `1 <= i < pairs.length`, we have `endi-1 == starti`.

Return ***any** valid arrangement of *`pairs`.

**Note:** The inputs will be generated such that there exists a valid arrangement of `pairs`.

 

Original
Python3
**Example 1:**

```
Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
Output: [[11,9],[9,4],[4,5],[5,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 9 == 9 = start1 
end1 = 4 == 4 = start2
end2 = 5 == 5 = start3

```

**Example 2:**

```
Input: pairs = [[1,3],[3,2],[2,1]]
Output: [[1,3],[3,2],[2,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 3 == 3 = start1
end1 = 2 == 2 = start2
The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.

```

**Example 3:**

```
Input: pairs = [[1,2],[1,3],[2,1]]
Output: [[1,2],[2,1],[1,3]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 2 == 2 = start1
end1 = 1 == 1 = start2

```

 

**Constraints:**

- 1 <= pairs.length <= 105
- pairs[i].length == 2
- 0 <= starti, endi <= 109
- starti != endi
- No two pairs are exactly the same.
- There exists a valid arrangement of pairs.

## Solution

**Language:** Python  
**Runtime:** 382 ms (beats 49.87%)  
**Memory:** 100.5 MB (beats 39.14%)  
**Submitted:** 2026-12-08T07:09:28.444Z  

```py
from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        balance = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            balance[u] += 1
            balance[v] -= 1

        # Start at the unique node with out_degree - in_degree == 1, if present
        start = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start = node
                break

        path = []

        def dfs(curr: int) -> None:
            while adj[curr]:
                nxt = adj[curr].pop()
                dfs(nxt)
            path.append(curr)

        dfs(start)
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
```

---

[View on LeetCode](https://leetcode.com/problems/valid-arrangement-of-pairs/)