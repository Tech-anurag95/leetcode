class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        def countln(node,m):
            while node:
                m+=1
                node=node.left
            return m
        def countrn(node,m):
            while node:
                m+=1
                node=node.right
            return m
        if root==None:
            return 0
        x=countln(root,0)
        y=countrn(root,0)
        if x==y:
            return (2**x)-1
        else:
            left=self.countNodes(root.left)
            right=self.countNodes(root.right)
        return 1+left+right