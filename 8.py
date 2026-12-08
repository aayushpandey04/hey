class Node: 
    def __init__(self, key): 
        self.key = key 
        self.left = None 
        self.right = None 
 
class BST: 
    def insert(self, root, key): 
        if root is None: 
            return Node(key) 
             
        if key < root.key: 
            root.left = self.insert(root.left, key) 
        elif key > root.key: 
            root.right = self.insert(root.right, key) 
             
        return root 
 
    def search(self, root, key): 
        if root is None or root.key == key: 
            return root 
             
        if key < root.key: 
            return self.search(root.left, key) 
        else: 
            return self.search(root.right, key) 
 
    def inorder(self, root): 
        if root is None: 
            return [] 
        return self.inorder(root.left) + [root.key] + self.inorder(root.right) 
 
    def preorder(self, root): 
        if root is None: 
            return [] 
        return [root.key] + self.preorder(root.left) + self.preorder(root.right) 
 
    def postorder(self, root): 
        if root is None: 
            return [] 
        return self.postorder(root.left) + self.postorder(root.right) + [root.key] 
 
    def minValueNode(self, node): 
        current = node 
        while current.left is not None: 
            current = current.left 
        return current 
 
    def delete(self, root, key): 
        if root is None: 
            return root 
             
        if key < root.key: 
            root.left = self.delete(root.left, key) 
        elif key > root.key: 
            root.right = self.delete(root.right, key) 
        else: 
            # Node with only one child or no child 
            if root.left is None: 
                return root.right 
            elif root.right is None: 
                return root.left 
                 
            # Node with two children: Get the inorder successor 
            temp = self.minValueNode(root.right) 
            root.key = temp.key 
            root.right = self.delete(root.right, temp.key) 
             
        return root 
 
# --- Execution --- 
bst = BST() 
root = None 
 
# Insert keys 
for key in [50, 30, 20, 40, 70, 60, 80]: 
    root = bst.insert(root, key) 
 
print("Inorder Traversal :", bst.inorder(root)) 
print("Preorder Traversal :", bst.preorder(root)) 
print("Postorder Traversal :", bst.postorder(root)) 
 
# Search for a key 
search_result = bst.search(root, 40) 
print("Search 40: ", "Found" if search_result else "Not Found") 
 
# Delete a key 
root = bst.delete(root, 20) 
print("After deleting 20 (Inorder):", bst.inorder(root)) 
 
