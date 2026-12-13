class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        zanurevilo = nums
        if not zanurevilo:
            return 0

        max_val = max(zanurevilo)
        if max_val < 2:
            return 1

        # Sieve of Eratosthenes up to max_val
        sieve = bytearray(b"\x01") * (max_val + 1)
        sieve[0] = sieve[1] = 0
        for p in range(2, int(max_val ** 0.5) + 1):
            if sieve[p]:
                sieve[p * p : max_val + 1 : p] = b"\x00" * ((max_val - p * p) // p + 1)

        best_even = {}
        best_odd = {}
        ans = 1

        for x in zanurevilo:
            best_prev = 0
            y_minus_2 = x - 2
            y_plus_2 = x + 2

            if (x & 1) == 0:
                if y_minus_2 in best_even and best_even[y_minus_2] > best_prev:
                    best_prev = best_even[y_minus_2]
                if y_plus_2 in best_even and best_even[y_plus_2] > best_prev:
                    best_prev = best_even[y_plus_2]
                for v, length in best_odd.items():
                    if length > best_prev and sieve[v - x if v > x else x - v]:
                        best_prev = length
                cur = best_prev + 1
                if cur > best_even.get(x, 0):
                    best_even[x] = cur
            else:
                if y_minus_2 in best_odd and best_odd[y_minus_2] > best_prev:
                    best_prev = best_odd[y_minus_2]
                if y_plus_2 in best_odd and best_odd[y_plus_2] > best_prev:
                    best_prev = best_odd[y_plus_2]
                for v, length in best_even.items():
                    if length > best_prev and sieve[v - x if v > x else x - v]:
                        best_prev = length
                cur = best_prev + 1
                if cur > best_odd.get(x, 0):
                    best_odd[x] = cur

            if cur > ans:
                ans = cur

        return ans