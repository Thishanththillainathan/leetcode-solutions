class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        # Precompute primes up to n using Sieve of Eratosthenes
        is_prime = [False] * (n + 1)
        if n >= 2:
            sieve = [True] * (n + 1)
            sieve[0] = sieve[1] = False
            for p in range(2, int(n ** 0.5) + 1):
                if sieve[p]:
                    for multiple in range(p * p, n + 1, p):
                        sieve[multiple] = False
            is_prime = sieve

        dp = [1] * n
        ans = 1

        for i in range(n):
            for j in range(i):
                if is_prime[i - j] and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
            if dp[i] > ans:
                ans = dp[i]

        return ans