class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        mx1 = 0
        mx2 = 0
        for x in nums:
            v = abs(x)
            if v > mx1:
                mx2 = mx1
                mx1 = v
            elif v > mx2:
                mx2 = v
        return mx1 * mx2 * 100000