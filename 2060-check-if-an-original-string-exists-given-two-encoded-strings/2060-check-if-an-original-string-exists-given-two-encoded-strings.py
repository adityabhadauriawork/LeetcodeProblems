from functools import cache

class Solution:
    def possiblyEquals(self, a: str, b: str) -> bool:
        @cache
        def solve(p: int, q: int, offset: int) -> bool:
            if p == len(a) and q == len(b): return offset == 0
            if p < len(a) and a[p].isdigit():
                val = 0
                for r in range(p, min(p + 3, len(a))):
                    if not a[r].isdigit(): break
                    val = val * 10 + int(a[r])
                    if solve(r + 1, q, offset + val): return True
                return False
            if q < len(b) and b[q].isdigit():
                val = 0
                for r in range(q, min(q + 3, len(b))):
                    if not b[r].isdigit(): break
                    val = val * 10 + int(b[r])
                    if solve(p, r + 1, offset - val): return True
                return False
            if offset > 0 and q < len(b): return solve(p, q + 1, offset - 1)
            if offset < 0 and p < len(a): return solve(p + 1, q, offset + 1)
            return offset == 0 and p < len(a) and q < len(b) and a[p] == b[q] and solve(p + 1, q + 1, 0)
        return solve(0, 0, 0)
