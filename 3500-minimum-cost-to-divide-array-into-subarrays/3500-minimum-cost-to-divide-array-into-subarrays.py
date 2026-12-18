from itertools import accumulate
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)
    nums_pref = list(accumulate(nums))
    cost_pref = list(accumulate(cost, initial=0))
    dp = [0] * (n + 1)

    for l in range(n - 1, -1, -1):
      dp[l] = min(
          dp[r + 1] + nums_pref[r] * (cost_pref[r + 1] - cost_pref[l])
          for r in range(l, n)
      ) + k * (cost_pref[-1] - cost_pref[l])

    return dp[0]
