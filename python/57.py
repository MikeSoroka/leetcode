class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        def isOverlap(int1, int2):
            left = min(int1, int2)
            right = max(int1, int2)

            return left[1] >= right[0]

        if not intervals:
            return [newInterval]

        res = []
        isAdded = False
        if intervals[0][0] > newInterval[0]:
            res.append(newInterval)
            isAdded = True
        for interval in intervals:
            if (not isAdded) and res and isOverlap(res[-1], newInterval):
                res[-1][0] = min(res[-1][0], newInterval[0])
                res[-1][1] = max(res[-1][1], newInterval[1])
                isAdded = True
            if res and isOverlap(res[-1], interval):
                res[-1][0] = min(res[-1][0], interval[0])
                res[-1][1] = max(res[-1][1], interval[1])
            else:
                if (not isAdded) and interval[0] > newInterval[1]:
                    res.append(newInterval)
                    isAdded = True
                res.append(interval)

        if (not isAdded) and res and isOverlap(res[-1], newInterval):
            res[-1][0] = min(res[-1][0], newInterval[0])
            res[-1][1] = max(res[-1][1], newInterval[1])
            isAdded = True
        elif not isAdded:
            res.append(newInterval)

        return res