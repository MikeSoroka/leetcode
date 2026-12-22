from collections import Counter
from heapq import heappop, heappush


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cs = Counter(s)
        if len(cs) <= k:
            return 0

        freqs = []
        for val in cs.values():
            heappush(freqs, val)

        res = 0
        for i in range(len(cs) - k):
            res += heappop(freqs)

        return res