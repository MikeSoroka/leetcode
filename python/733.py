class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        nr = len(image)
        nc = len(image[0])

        def neigs(pair):
            r, c = pair
            for dr, dc in ((-1, 0), (0, -1), (0, 1), (1, 0)):
                if 0 <= r + dr < nr and 0 <= c + dc < nc:
                    yield (r + dr, c + dc)

        old = image[sr][sc]
        stack = [(sr, sc)]
        visited = set()
        while stack:
            curr = stack.pop()
            if curr in visited:
                continue
            visited.add(curr)
            image[curr[0]][curr[1]] = color
            for r, c in neigs(curr):
                if image[r][c] == old:
                    stack.append((r, c))

        return image

