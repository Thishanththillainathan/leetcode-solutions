class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0

        # 1. Ignore leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # 2. Determine sign
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3 & 4. Convert digits and clamp to 32-bit signed integer range
        INT_MAX = (2**31) - 1   #  2147483647
        INT_MIN = -(2**31)     # -2147483648
        limit_div = INT_MAX // 10

        res = 0
        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            if res > limit_div or (res == limit_div and digit > 7):
                return INT_MAX if sign == 1 else INT_MIN

            res = res * 10 + digit
            i += 1

        return sign * res