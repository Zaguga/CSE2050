from dictionary_bst import DictionaryBST
from dictionary_bst import Node
import unittest

class TestNode(unittest.TestCase):
    def test_node_initialization(self):
        '''testing the initialization of a Node'''
        node = Node("comer", "to eat")
        self.assertEqual(node.word, "comer")
        self.assertEqual(node.meaning, "to eat")
        self.assertIsNone(node.left)
        self.assertIsNone(node.right)

class TestDictionaryBST(unittest.TestCase):
    def setUp(self):
        '''creating a default dictionary for testing'''
        self.entries = {
            "comer": "to eat",
            "beber": "to drink",
            "hablar": "to speak",
            "leer": "to read",
            "escribir": "to write"
        }
        self.bst = DictionaryBST(self.entries)

    def test_insert_and_search(self):
        '''testing the insert and search methods'''
        self.bst.insert("correr", "to run")
        self.assertEqual(self.bst.search("correr"), "to run")
        self.assertEqual(self.bst.search("comer"), "to eat")
        self.assertIsNone(self.bst.search("noexisto"))

    def test_print_alphabetical(self):
        '''testing the print_alphabetical method'''
        expected_output = [
            ("beber", "to drink"),
            ("comer", "to eat"),
            ("escribir", "to write"),
            ("hablar", "to speak"),
            ("leer", "to read")
        ]
        self.assertEqual(list(self.bst.print_alphabetical()), expected_output)

unittest.main()
