class Node:
    """
    A class to represent a node in the tree.
    """
    def __init__(self, word, meaning):

        self.word = word
        self.meaning = meaning
        self.left = None
        self.right = None
        self.height = 1  # Height of the node for balancing purposes


class DictionaryBST:
    """
    A class to represent a dictionary using self-balancing trees.
    
    Methods:
        insert(word, meaning): Insert a word and its meaning into the dictionary.
        search(word): Search for a word in the dictionary and return its meaning.
        print_alphabetical(): Return all dictionary entries in alphabetical order.
    """
    def __init__(self, entries: dict[str, str] | None = None):
        """
        Parameters:
        entries (dict[str, str] | None, optional): A dictionary with string words and meanings.
                                                  Defaults to None if not provided.
        """
        self.root = None
        
        # Initialize the tree with the provided entries if any
        if entries:
            for word, meaning in entries.items():
                self.insert(word, meaning)

    def _insert(self, node, word, meaning):
        """
        This function inserts a word into the tree and balances it. It is hidden to work behind the scenes.
        The tree will be self balancing so all operations will be O(log n) on average.
        """

        # If the tree is empty, create a new node
        if node is None: 
            return Node(word, meaning)

        # If the word is less than the current node's word, go left
        if word < node.word: 
            node.left = self._insert(node.left, word, meaning)

        # If the word is greater than the current node's word, go right
        elif word > node.word:
            node.right = self._insert(node.right, word, meaning)

        # Otherwise, update existing
        else:
            node.meaning = meaning  
            return node

        # Update the height of the ancestor node
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

        # Calculate the balance factor
        balance = self._get_balance(node)

        # Rotate if unbalanced
        # Left Left Case
        if balance > 1 and word < node.left.word:
            return self._rotate_right(node)
        
        # Right Right Case
        if balance < -1 and word > node.right.word:  
            return self._rotate_left(node)
        
        # Left Right Case
        if balance > 1 and word > node.left.word: 
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        # Right Left Case
        if balance < -1 and word < node.right.word:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def insert(self, word, meaning):
        """
        Insert a word and its meaning into the tree. If inserting a duplicate word updates the meaning.
        
        Args:
            word (str): The word to insert.
            meaning (str): The meaning of the word.
        """
        self.root = self._insert(self.root, word, meaning)

    def _search(self, node, word):
        """
        This function searches for a word in the tree. It is hidden to work behind the scenes.
        """
        # If the tree is empty or the word is not found, return None
        if node is None:
            return None
        
        # If the word is less than the current node's word, go left
        if word < node.word:
            return self._search(node.left, word)
        
        # If the word is greater than the current node's word, go right
        elif word > node.word:
            return self._search(node.right, word)
        
        # If the word is found, return its meaning
        else:
            return node.meaning
        
    def search(self, word):
        """
        Search for a word in the tree and return its meaning.
        
        Args:
            word (str): The word to search for.
        
        Returns:
            str: The meaning of the word if found, else return None
        """
        return self._search(self.root, word)
    
    def _get_balance(self, node):
        """
        This function calculates the balance factor of a node.
        """
        # If the node is None, return 0
        if node is None:
            return 0
        
        # Returns the height of the left subtree minus the height of the right subtree
        return self._get_height(node.left) - self._get_height(node.right)
    
    def _get_height(self, node):
        """
        This function returns the height of a node.
        """
        # Returns the height of the node if it exists, else returns 0
        return node.height if node else 0

    def _rotate_left(self, z):
        """
        This function performs a left rotation on the subtree rooted at z.
        It does this only if the subtree is unbalanced to the right.
        """
        # If the subtree is empty, return None
        if z is None:
            return None
        
        # Perform the rotation
        # z is the root of the subtree, y is the right child of z
        # T2 is the left child of y
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2

        # Update the heights of z and y
        # z becomes the left child of y, so we need to update their heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def _rotate_right(self, z):
        """
        This function performs a right rotation on the subtree rooted at z.
        It does this only if the subtree is unbalanced to the left.
        """
        # If the subtree is empty, return None
        if z is None:
            return None
        
        # Perform the rotation
        # z is the root of the subtree, y is the left child of z
        # T3 is the right child of y
        # y becomes the new root of the subtree, and z becomes its right child
        # T3 becomes the left child of z
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3

        # Update the heights of z and y
        # z becomes the right child of y, so we need to update their heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def print_alphabetical(self):
        """
        Retrieve all dictionary entries in alphabetical order.
        
        Returns:
            list of tuple: List of tuples, each containing (word, meaning).
        """
        # Perform an in-order traversal to get the words in alphabetical order
        # This is a public method that can be called by the user

        result = []
        self._in_order_traversal(self.root, result)
        return result

    def _in_order_traversal(self, node, result):
        """
        This function performs an in-order traversal of the tree.
        It is hidden to work behind the scenes.
        """
        if node:
            self._in_order_traversal(node.left, result)
            result.append((node.word, node.meaning))
            self._in_order_traversal(node.right, result)

        
    # Feel free to implement other helper and private methods
