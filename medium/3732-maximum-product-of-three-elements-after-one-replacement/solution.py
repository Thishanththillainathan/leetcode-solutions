from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first_max = 0
        second_max = 0

        for num in nums:
            val = abs(num)
            if val >= first_max:
                second_max = first_max
                first_max = val
            elif val > second_max:
                second_max = val

        return first_max * second_max * 100_000