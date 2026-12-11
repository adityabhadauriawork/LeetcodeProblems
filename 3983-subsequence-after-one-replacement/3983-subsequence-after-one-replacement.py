class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        if pref[n - 1] != -1:
            return True

        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        for i in range(n):
            left_idx = pref[i - 1] if i > 0 else -1
            right_idx = suff[i + 1] if i + 1 < n else m

            if i > 0 and left_idx == -1:
                continue
            if i + 1 < n and right_idx == -1:
                continue

            if right_idx - left_idx > 1:
                return True

        return False
