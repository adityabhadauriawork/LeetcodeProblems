class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        min_diff = float('inf')
        prefix = 0
        suffix = sum(nums)
        
        for i, num in enumerate(nums):
            prefix += num
            suffix -= num
            
            prefix_avg = prefix // (i + 1)
            suffix_avg = 0 if i == n - 1 else suffix // (n - 1 - i)
            
            diff = abs(prefix_avg - suffix_avg)
            if diff < min_diff:
                ans = i
                min_diff = diff
                
        return ans