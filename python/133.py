"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        def run(node):
            if not node:
                return None

            visited = set()
            stack = [node]

            adj = {}

            while stack:
                current = stack.pop()
                if current in visited:
                    continue

                visited.add(current)
                adj[current.val] = set()
                for neighbor in current.neighbors:
                    adj[current.val].add(neighbor.val)
                    if neighbor not in visited:
                        stack.append(neighbor)

            news = {i: Node(val=i) for i in adj}
            stack = [1]
            visited = set()
            while stack:
                current = stack.pop()
                if current in visited:
                    continue

                visited.add(current)
                curnode = news[current]
                for neig in adj[current]:
                    curnode.neighbors.append(news[neig])
                    if neig not in visited:
                        stack.append(neig)

        visited = set()
        vertices = [1]
        for vertice:
            if vertice in visited:
                continue

            run(vertice)
            visited.add(vertice)

        return news[1]

