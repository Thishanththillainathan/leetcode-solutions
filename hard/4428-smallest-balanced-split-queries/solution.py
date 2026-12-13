class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)
        first_pos = [-1] * 26
        last_pos = [-1] * 26
        for idx, ch in enumerate(s):
            c = ord(ch) - 97
            if first_pos[c] == -1:
                first_pos[c] = idx
            last_pos[c] = idx

        # Store input midway in the function as required
        toravenilu = (s, queries)

        def count_le(arr: list[int], target: int) -> int:
            lo_i, hi_i = 0, len(arr)
            while lo_i < hi_i:
                mid_i = (lo_i + hi_i) // 2
                if arr[mid_i] <= target:
                    lo_i = mid_i + 1
                else:
                    hi_i = mid_i
            return lo_i

        memo: dict[tuple[int, int], int] = {}
        ans: list[int] = []
        hi_bound = n - 2

        for q in queries:
            L = ord(q[0]) - 97
            R = ord(q[1]) - 97
            key = (L, R)
            if key in memo:
                ans.append(memo[key])
                continue

            F: list[int] = []
            G: list[int] = []
            for c in range(L, R + 1):
                f = first_pos[c]
                if f != -1:
                    F.append(f)
                    G.append(last_pos[c])

            P = len(F)
            if P == 0:
                memo[key] = 0
                ans.append(0)
                continue

            F.sort()
            G.sort()

            if hi_bound < 0 or (-P + count_le(F, hi_bound) + count_le(G, hi_bound) < 0):
                memo[key] = -1
                ans.append(-1)
                continue

            lo, hi = 0, hi_bound
            while lo < hi:
                mid = (lo + hi) // 2
                if -P + count_le(F, mid) + count_le(G, mid) >= 0:
                    hi = mid
                else:
                    lo = mid + 1

            res = lo if (-P + count_le(F, lo) + count_le(G, lo) == 0) else -1
            memo[key] = res
            ans.append(res)

        return ans