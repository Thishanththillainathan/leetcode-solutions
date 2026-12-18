from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Prefix sums of nums
        pref_nums = [0] * n
        cur = 0
        for i in range(n):
            cur += nums[i]
            pref_nums[i] = cur
            
        # Suffix sums of cost (suf_cost[n] = 0)
        suf_cost = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf_cost[i] = suf_cost[i + 1] + cost[i]
            
        INF = 10**30
        dp = [INF] * (n + 1)
        dp[n] = 0
        
        for i in range(n - 1, -1, -1):
            best = INF
            base_cost = suf_cost[i]
            for r in range(i, n):
                piece_cost = suf_cost[i] - suf_cost[r + 1]
                cur_total = (
                    (pref_nums[r] + k) * piece_cost
                    + k * suf_cost[r + 1]
                    + dp[r + 1]
                )
                if cur_total < best:
                    best = cur_total
            dp[i] = best
            
        return dp[0]