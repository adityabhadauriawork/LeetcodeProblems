from collections import defaultdict
from typing import List


class Solution:

    def matchReplacement(
        self, s: str, sub: str, mappings: List[List[str]]
    ) -> bool:
        replacement_map = defaultdict(set)
        for old_char, new_char in mappings:
            replacement_map[old_char].add(new_char)

        m, n = len(s), len(sub)
        for i in range(m - n + 1):
            if all(
                s[i + j] == sub[j] or s[i + j] in replacement_map[sub[j]]
                for j in range(n)
            ):
                return True

        return False