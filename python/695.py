class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        nr = len(grid)
        nc = len(grid[0])

        res = 0

        def neigs(cell):
            cr, cc = cell
            for dr, dc in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                if 0 <= cr + dr < nr and 0 <= cc + dc < nc:
                    yield (cr + dr, cc + dc)

        visited = [[0 for _ in range(nc)] for _ in range(nr)]
        for r in range(nr):
            for c in range(nc):
                if visited[r][c] or (not grid[r][c]):
                    continue

                area = 0
                stack = [(r, c)]
                while stack:
                    curr = stack.pop()
                    if visited[curr[0]][curr[1]]:
                        continue
                    area += 1
                    visited[curr[0]][curr[1]] = 1

                    for neig_r, neig_c in neigs(curr):
                        if grid[neig_r][neig_c]:
                            stack.append((neig_r, neig_c))

                res = max(res, area)

        return res