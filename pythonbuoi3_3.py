class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

class BST:
    def __init__(self):
        self.root = None
#cau1
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if key < node.val:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert_recursive(node.left, key)
        else:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert_recursive(node.right, key)
# Câu 2: Tìm kiếm một phần tử
    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):

        if node is None:
            return False

        if node.val == key:
            return True

        if key < node.val:
            return self._search_recursive(node.left, key)

        return self._search_recursive(node.right, key)
# Câu 3: Duyệt cây trung tố
    def inorder(self, node):
        if node:
            self.inorder(node.left)     
            print(node.val, end=" ")   
            self.inorder(node.right)    