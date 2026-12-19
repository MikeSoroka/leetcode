# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent = {root: None}
        stack = [root]
        while stack:
            curr = stack.pop()
            # if curr.val == target:
            #     target_node = curr
            if curr.left:
                stack.append(curr.left)
                parent[curr.left] = curr
            if curr.right:
                stack.append(curr.right)
                parent[curr.right] = curr

        visited = set()
        result = []

        def traverse(node, dist):
            visited.add(node.val)
            if dist == 0:
                result.append(node.val)
            else:
                if parent[node] and (parent[node].val not in visited):
                    traverse(parent[node], dist - 1)
                if node.left and (node.left.val not in visited):
                    traverse(node.left, dist - 1)
                if node.right and (node.right.val not in visited):
                    traverse(node.right, dist - 1)

        traverse(target, k)

        return result

