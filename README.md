Binary Search Tree (BST) Implementation
=======================================

Requirements:
-------------
- Python 3.x installed on your machine.

Files Included:
---------------
1. bst.py  - The source code containing the BST class and a demo runner.

How to Run:
-----------
1. Save the python code into a file named "bst.py".
2. Open your terminal or command prompt.
3. Navigate to the directory where you saved the file.
4. Run the following command:

   python bst.py

Expected Output:
----------------
The script will demonstrate:
1. Insertion of 7 integers.
2. Printing the tree in ascending order (In-order traversal).
3. Finding the Min and Max values.
4. Searching for an existing value (20) and a non-existing value (99).
5. Deletion of a Leaf node (node with no children).
6. Deletion of a Node with one child.
7. Deletion of a Node with two children (replaces with inorder successor).

Integration:
------------
To use this in your own project, import the class:

    from bst import BinarySearchTree
    
    my_tree = BinarySearchTree()
    my_tree.insert(10)
    # ...
