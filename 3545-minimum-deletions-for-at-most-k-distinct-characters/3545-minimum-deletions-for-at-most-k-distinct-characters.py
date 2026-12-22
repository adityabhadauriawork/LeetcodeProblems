from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        return sum(freqs[:-k]) if len(freqs) > k else 0
