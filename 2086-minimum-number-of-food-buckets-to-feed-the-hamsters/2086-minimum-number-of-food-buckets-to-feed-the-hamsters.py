class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        last_bucket = -2  # Tracks the index of the most recently placed bucket
        n = len(hamsters)

        for i, ch in enumerate(hamsters):
            if ch == 'H':
                # 1. Check if the hamster is already fed by a bucket to its left
                if last_bucket == i - 1:
                    continue
                
                # 2. Greedily try to place a bucket to its right (can also feed i + 2)
                if i + 1 < n and hamsters[i + 1] == '.':
                    last_bucket = i + 1
                    buckets += 1
                
                # 3. Otherwise, place a bucket to its left if available
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    last_bucket = i - 1
                    buckets += 1
                
                # 4. No adjacent empty spot exists
                else:
                    return -1

        return buckets
