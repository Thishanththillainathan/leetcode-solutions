class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -(2**31)      # -2147483648
        INT_MAX = (2**31) - 1    #  2147483647

        rev = 0
        while x != 0:
            next_x = int(x / 10)
            digit = x - next_x * 10
            x = next_x

            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0
            if rev < int(INT_MIN / 10) or (rev == int(INT_MIN / 10) and digit < -8):
                return 0

            rev = rev * 10 + digit

        return rev