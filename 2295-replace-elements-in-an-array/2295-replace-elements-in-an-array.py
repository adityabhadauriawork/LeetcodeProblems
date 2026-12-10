class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_to_idx = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = num_to_idx.pop(old_val)
            nums[idx] = new_val
            num_to_idx[new_val] = idx
            
        return nums
