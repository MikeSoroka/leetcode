class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        adj = [[] for _ in range(n)]
        for a, b in pairs:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        res = [s[i] for i in range(n)]
        for i in range(n):
            if i in visited:
                continue
            component = []
            stack = [i]
            while stack:
                curr = stack.pop()
                if curr in visited:
                    continue
                visited.add(curr)
                component.append(curr)
                for neig in adj[curr]:
                    if neig not in visited:
                        stack.append(neig)

            for char, index in zip(sorted([s[i] for i in component]), sorted(component)):
                res[index] = char

        return ''.join(res)



