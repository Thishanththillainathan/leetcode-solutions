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