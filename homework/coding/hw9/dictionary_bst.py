class Node:
    """A class to represent a node in the tree."""
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
        self.left = None
        self.right = None



class DictionaryBST:
    """A class to represent a dictionary using self-balancing trees."""
    def __init__(self, entries: dict[str, str] | None = None):
        """Initialize the balanced BST dictionary with an optional list of entries."""
        self.root = None
        if entries is not None:
            for word, meaning in entries.items():
                self.insert(word, meaning)



    def insert(self, word, meaning):#might need to fix this/make a helper for it
        """Insert a word and its meaning into the tree. If inserting a duplicate word updates the meaning."""
        self.root = self._insert(self.root, word, meaning)
    def _insert(self, node, word, meaning):
        """Helper method to insert a word and its meaning into the tree. Needed to pass a node."""
        if node is None:
            return Node(word, meaning)
        if node.word > word:
            node.left = self._insert(node.left, word, meaning)
        elif node.word < word:
            node.right = self._insert(node.right, word, meaning)
        else:
            node.meaning = meaning
        return node


    def search(self, word):
        """Search for a word in the tree and return its meaning.Returns: The meaning of the word if found, else return None"""
        return self._search(self.root, word)
    def _search(self, node, word):
        """Helper method to search for a word in the tree. Needed because of search parameters dont pass a node"""
        if node is None:
            return None
        if node.word == word:
            return node.meaning
        elif node.word > word:
            return self._search(node.left, word)
        elif node.word < word:
            return self._search(node.right, word)


    def print_alphabetical(self):
        """Retrieve all dictionary entries in alphabetical order. Returns: List of tuples, each containing (word, meaning)."""
        result = []
        self._inorder(self.root, result)
        return result
    def _inorder(self, node, result):
        """Inorder traversal of the tree."""
        if node is not None:
            self._inorder(node.left, result)
            result.append((node.word, node.meaning))
            self._inorder(node.right, result)