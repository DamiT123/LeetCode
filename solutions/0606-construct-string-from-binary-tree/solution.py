# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        res = [] #temporary editing array
        
        def preorder(root): #recursion
            if not root: #if no node go to next node
                return 
            
            res.append("(")
            res.append(str(root.val)) #turn into str so we can keep appending char
            if not root.left and  root.right: #if no node on left but one on right
                res.append("()") 

            #recursion for all of the nodes
            preorder(root.left) 
            preorder(root.right)
            res.append(")")
        
        preorder(root) #call the function
        return "".join(res)[1:-1] # join every appended array index one string but remove the first and second value = "()" that was around the root as we didnt need that for the solution

        
