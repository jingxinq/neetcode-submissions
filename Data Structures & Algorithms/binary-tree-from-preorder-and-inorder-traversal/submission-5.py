# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # preorder : root > left > right
        # inorder : left > root > right
        
        n = len(preorder)
        inorder_idx_map = {val: i for i, val in enumerate(inorder)}
        self.pre_idx = 0
        def dfs(l, r):
            if l > r:
                return None
            
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)
            mid = inorder_idx_map[root_val]
            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)
            return root
    
        return dfs(0, n-1)
            

