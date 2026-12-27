from heapq import heappop, heappush
class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        n = len(tasks)
        timer = 0
        pq = []  # duration, index
        ordered = sorted(zip(tasks, list(range(n))))
        cur = 0
        res = []
        while cur < len(tasks) or pq:
            while cur < n and ordered[cur][0][0] <= timer:
                heappush(pq, (ordered[cur][0][1], ordered[cur][1]))
                cur += 1

            if not pq:
                timer = ordered[cur][0][0]
                heappush(pq, (ordered[cur][0][1], ordered[cur][1]))

                while cur < n - 1 and ordered[cur + 1][0] == timer:
                    cur += 1
                    heappush(pq, (ordered[cur][0][1], ordered[cur][1]))

                cur += 1

            if pq:
                dur, ind = heappop(pq)
                timer += dur
                res.append(ind)

        return res
