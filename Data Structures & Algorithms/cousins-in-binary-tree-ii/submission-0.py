# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def replaceValueInTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        q = deque([root])
        curr_level_sum = root.val

        while q:
            next_level_sum = 0
            for _ in range(len(q)):
                node = q.popleft()
                node.val = curr_level_sum - node.val

                sibling_sum = (node.left.val if node.left else 0) + (
                    node.right.val if node.right else 0
                )
                next_level_sum += sibling_sum

                if node.left:
                    node.left.val = sibling_sum
                    q.append(node.left)
                if node.right:
                    node.right.val = sibling_sum
                    q.append(node.right)

            curr_level_sum = next_level_sum

        return root
        