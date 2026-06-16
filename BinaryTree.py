from collections import deque

# 01. Реализовать структуру данных "Двоичное дерево" с методами вставки и поиска элемента
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class BinaryTree:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)


    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value):
        if node is None:
            return False
        if node.value == value:
            return True
        elif value < node.value:
            return self._search(node.left, value)
        else:
            return self._search(node.right, value)
    
# 02. Реализовать функцию для обхода двоичного дерева в ширину (Breadth-First Traversal)    
    def bft(self):
        if self.root is None:
            return
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            print(node.value, end=' ')
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

# Пример использования #01:        
bt = BinaryTree()
bt.insert(5)
bt.insert(3)
bt.insert(7)
bt.insert(1)

print(bt.search(3))   # True
print(bt.search(7))   # True
print(bt.search(99))  # False
        
# Пример использования #02:
print()
print("Обход в ширину:")
bt.bft()  # Вывод: 5 3 7 1
print()

#03 Реализовать функции для обхода двоичного дерева в глубину (Depth-First Traversal) - Preorder, Inorder, Postorder 
def dfs_preorder(node):
    if node:
        print(node.value, end=' ')
        dfs_preorder(node.left)
        dfs_preorder(node.right)

def dfs_inorder(node):
    if node:
        dfs_inorder(node.left)
        print(node.value, end=' ')
        dfs_inorder(node.right)

def dfs_postorder(node):
    if node:
        dfs_postorder(node.left)
        dfs_postorder(node.right)
        print(node.value, end=' ')

# Пример использования #03:
print()
print("Preorder:")   # 5 3 1 7
dfs_preorder(bt.root)

print()
print("Inorder:")    # 1 3 5 7 
dfs_inorder(bt.root)

print()
print("Postorder:")  # 1 3 7 5
dfs_postorder(bt.root)     
print()

#04. класс AVLTree, который наследует класс BinaryTree и добавляет операции балансировки при вставке элементов.
# реализуйте методы для поворотов (left_rotate, right_rotate)и балансировки (rebalance)
class AVLTree(BinaryTree):
    def insert(self, root, value):
        if not root:
            return Node(value)
        elif value < root.value:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        balance = self.get_balance(root)

        # Left Left 
        if balance > 1 and value < root.left.value:
            return self.right_rotate(root)

        # Right Right 
        if balance < -1 and value > root.right.value:
            return self.left_rotate(root)

        # Left Right 
        if balance > 1 and value > root.left.value:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Right Left 
        if balance < -1 and value < root.right.value:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root
    
    def left_rotate(self, z):
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y
    
    def right_rotate(self, z):
        y = z.left
        T2 = y.right

        y.right = z
        z.left = T2

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y
    
    def get_height(self, node):
        if not node:
            return 0
        return node.height
    
    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)
    
# Пример использования #04:
print()
avl = AVLTree()
avl.root = avl.insert(avl.root, 10)
avl.root = avl.insert(avl.root, 20)
avl.root = avl.insert(avl.root, 30)
avl.root = avl.insert(avl.root, 40)
avl.root = avl.insert(avl.root, 50)
avl.root = avl.insert(avl.root, 25)
print("Обход в ширину AVL дерева:")
avl.bft()  # Вывод: 30 20 40 10 50 25
