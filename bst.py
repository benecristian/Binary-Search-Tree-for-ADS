class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    # --- Public Methods ---

    def insert(self, key):
        """Inserts a new key into the BST."""
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def search(self, key):
        """Returns True if key is found, False otherwise."""
        return self._search_recursive(self.root, key)

    def find_min(self):
        """Returns the minimum value in the BST."""
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.key

    def find_max(self):
        """Returns the maximum value in the BST."""
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.key

    def delete(self, key):
        """Deletes a node with the specific key."""
        self.root = self._delete_recursive(self.root, key)

    # --- Helper (Recursive) Methods ---

    def _insert_recursive(self, current_node, key):
        if key < current_node.key:
            if current_node.left is None:
                current_node.left = Node(key)
            else:
                self._insert_recursive(current_node.left, key)
        elif key > current_node.key:
            if current_node.right is None:
                current_node.right = Node(key)
            else:
                self._insert_recursive(current_node.right, key)
        # If key == current_node.key, we do nothing (no duplicates allowed in this implementation)

    def _search_recursive(self, current_node, key):
        if current_node is None:
            return False
        if key == current_node.key:
            return True
        elif key < current_node.key:
            return self._search_recursive(current_node.left, key)
        else:
            return self._search_recursive(current_node.right, key)

    def _delete_recursive(self, current_node, key):
        if current_node is None:
            return current_node

        # 1. Find the node to be deleted
        if key < current_node.key:
            current_node.left = self._delete_recursive(current_node.left, key)
        elif key > current_node.key:
            current_node.right = self._delete_recursive(current_node.right, key)
        else:
            # 2. Node found. Handle the three deletion cases:
            
            # Case A: Node has no children (Leaf) or only one child
            if current_node.left is None:
                return current_node.right
            elif current_node.right is None:
                return current_node.left

            # Case B: Node has two children
            # Find the inorder successor (smallest node in the right subtree)
            temp_val = self._find_min_value(current_node.right)
            current_node.key = temp_val
            # Delete the inorder successor
            current_node.right = self._delete_recursive(current_node.right, temp_val)

        return current_node

    def _find_min_value(self, node):
        """Helper to find the smallest value starting from a specific node."""
        current = node
        while current.left is not None:
            current = current.left
        return current.key

    def inorder_traversal(self):
        """Prints the tree in ascending order."""
        result = []
        self._inorder_recursive(self.root, result)
        print("Tree contents:", result)

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

# --- Execution Block ---
if __name__ == "__main__":
    bst = BinarySearchTree()
    
    print("--- Inserting 50, 30, 20, 40, 70, 60, 80 ---")
    elements = [50, 30, 20, 40, 70, 60, 80]
    for el in elements:
        bst.insert(el)
    
    bst.inorder_traversal()
    
    print(f"\nMin value: {bst.find_min()}")
    print(f"Max value: {bst.find_max()}")
    
    print(f"\nSearch for 20: {bst.search(20)}")
    print(f"Search for 99: {bst.search(99)}")
    
    print("\n--- Deleting 20 (Leaf Node) ---")
    bst.delete(20)
    bst.inorder_traversal()
    
    print("\n--- Deleting 30 (One Child) ---")
    bst.delete(30)
    bst.inorder_traversal()
    
    print("\n--- Deleting 50 (Two Children - Root) ---")
    bst.delete(50)
    bst.inorder_traversal()
