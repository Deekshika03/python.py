#univalued tree
class Solution:
    def isUnivalTree(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return True

            if node.val != root.val:
                return False

            return dfs(node.left) and dfs(node.right)

        return dfs(root)


#traversal

#inorder
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:   #inorderTraversal=left->root->right
        ans=[]
        def inorder(node):
            if not node:
                return 
            inorder(node.left)     
            ans.append(node.val)   # ans  se  store root node ki val append krne k liye
            inorder(node.right)    
        inorder(root)
        return ans

#preorder
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        def preorder(node):
            if not node:
                return
            ans.append(node.val)
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ans

#postorder

class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []

        def postorder(node):
            if not node:
                return

            postorder(node.left)
            postorder(node.right)
            ans.append(node.val)

        postorder(root)
        return ans


*******************************************************************************************************************
#convert sorted array to binary search tree

    class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            root = TreeNode(nums[mid])
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root
        return build(0, len(nums) - 1)   


*******************************************************************************************************************
# maximum depth

class sol:
def max_depth(self,root):
    if not root:
        return 0
    else:
        return 1+max(
            self.max_depth(root.left) ,
            self.max_depth(root.right)
        )
    
*******************************************************************************************************************

