# Time Complexity: O(h) constructor, next() is O(1) amortized, hasNext() is O(1)
# Space Complexity: O(h)
# Approach: Binary Tree, DFS, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        # this is not a path!
        # example: stack=[1, 2, 3]
        # means are going to visit 3 next, then 3's right subtree, then 2
        # then 2's right subtree, then 1 and then 1's right subtree
        self.stack = [] 
        self.pushLeft(root)

    def pushLeft(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()

        self.pushLeft(node.right)

        return node.val

    def hasNext(self) -> bool:
        return len(self.stack) > 0


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()


# Time Complexity: O(h) constructor, next() is O(1) amortized, hasNext() is O(1)
# Space Complexity: O(h)
# Approach: Binary Tree, DFS, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = [] # the nodes where we need to check right subtree
        self.pushLeft(root)

    def pushLeft(self, root):
        node = root
        while(node is not None):
            self.stack.append(node)
            node = node.left
            
    def next(self) -> int:
        self.node = self.stack.pop()
        if self.node.right:
            self.pushLeft(self.node.right)
        return self.node.val

    def hasNext(self) -> bool:
        return len(self.stack) != 0


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()



# Time Complexity: O(h) worst on next() but O(1) average, other ops are O(1)
# Space Complexity: O(h)
# Approach: Binary Tree, DFS, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.root = root
        self.node = None
        self.path = []
        self.dirs = []

    def first(self) -> int:
        self.node = self.root
        self.path = [self.node]
        self.dirs = []
        while self.node.left is not None:
            self.node = self.node.left
            self.path.append(self.node)
            self.dirs.append("l")

    def next(self) -> int:
        # case 0: first time calling next()
        if self.node is None:
            self.first()
        # case 1: we are rightmost node in a subtree
        # traverse up until this is not longer the case, return that root
        elif self.node.right is None:
            if self.dirs[-1] == "l":
                self.dirs.pop()
                self.path.pop()
            else:
                while self.dirs[-1] == "r":
                    self.dirs.pop()
                    self.path.pop()
                self.dirs.pop()
                self.path.pop()
            self.node = self.path[-1]
        # case 2: the node's descendent is next, go right one and left all the way
        elif self.node.right is not None:
            self.node = self.node.right
            self.path.append(self.node)
            self.dirs.append("r")
            while self.node.left is not None:
                self.node = self.node.left
                self.path.append(self.node)
                self.dirs.append("l")
        return self.node.val

    def hasNext(self) -> bool:
        if len(self.path) == 0: return self.root is not None
        for d in self.dirs:
            if d == "l": return True
        return self.node.right is not None


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()



# Time Complexity: O(n) for preprocessing and O(1) for other ops
# Space Complexity: O(n)
# Approach: DFS, Array, Recursion, Binary Tree
# NOTE: This is cheating since tree must be constant
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.inorder = []
        self.i = -1
        def dfs(node=root):
            if node is not None:
                dfs(node.left)
                self.inorder.append(node.val)
                dfs(node.right)
        dfs()

    def next(self) -> int:
        self.i+=1
        return self.inorder[self.i]

    def hasNext(self) -> bool:
        return self.i <= len(self.inorder)-2


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
