from collections import Counter


class Solution:

    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        extra = len(counts) - k
        if extra <= 0:
            return 0
        return sum(counts[:extra])