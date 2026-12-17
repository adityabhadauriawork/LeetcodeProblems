class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        sz = len(nums)
        if sz <= 3:
            return sz

        pref, suff = [2] * sz, [2] * sz
        pref[0] = suff[-1] = 1

        for idx in range(2, sz):
            if nums[idx] - nums[idx - 1] == nums[idx - 1] - nums[idx - 2]:
                pref[idx] = pref[idx - 1] + 1

        for idx in range(sz - 3, -1, -1):
            if nums[idx + 1] - nums[idx] == nums[idx + 2] - nums[idx + 1]:
                suff[idx] = suff[idx + 1] + 1

        ans = 3
        for idx in range(sz):
            ans = max(ans, pref[idx], suff[idx])
            if idx > 0:
                ans = max(ans, pref[idx - 1] + 1)
            if idx < sz - 1:
                ans = max(ans, suff[idx + 1] + 1)
            if 0 < idx < sz - 1:
                diff = nums[idx + 1] - nums[idx - 1]
                if diff % 2 == 0:
                    step = diff // 2
                    cur = 3
                    if idx > 1 and nums[idx - 1] - nums[idx - 2] == step:
                        cur += pref[idx - 1] - 1
                    if idx < sz - 2 and nums[idx + 2] - nums[idx + 1] == step:
                        cur += suff[idx + 1] - 1
                    ans = max(ans, cur)

        return ans
