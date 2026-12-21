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