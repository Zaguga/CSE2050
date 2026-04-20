from linkedlist import Node, LinkedList
import unittest

class TestNode(unittest.TestCase):#good
    def test_node_init(self):
        '''testing node initialization'''
        node1 = Node(10)
        self.assertEqual(node1.item, 10)
        self.assertEqual(node1.link, None)
    
    def test_node_repr(self):
        '''testing node tostring'''
        node1 = Node(10)
        self.assertEqual(repr(node1), f"Node({node1.item})")

class TestLinkedList(unittest.TestCase):
    def test_empty_init(self):
        '''testing creating LL object with empty list'''
        LL1 = LinkedList()
        self.assertEqual(len(LL1), 0)
        self.assertEqual(LL1.get_head(), None)
        self.assertEqual(LL1.get_tail(), None)

    def test_empty_add_last(self):
        '''testing adding to empty LL'''
        LL1 = LinkedList()
        for i in range(5):
            LL1.add_last(i)
            self.assertEqual(len(LL1), i+1)
            self.assertEqual(LL1.get_head(),0)
            self.assertEqual(LL1.get_tail(),i) 
    
    def test_init(self):
        '''testing initalizing with a given list'''
        LL2 = LinkedList(['a','b','c'])
        self.assertEqual(len(LL2), 3)
        self.assertEqual(LL2.get_head(), 'a')
        self.assertEqual(LL2.get_tail(), 'c')

    def test_add_first(self):
        '''adding onto an existing LL'''
        LL2 = LinkedList(['a','b','c'])
        starting_len = 3
        for i in range(5):
            starting_len +=1
            LL2.add_last(i)
            self.assertEqual(len(LL2),starting_len)
            self.assertEqual(LL2.get_head(),'a')
            self.assertEqual(LL2.get_tail(),i)

    def test_remove_first(self):
        '''testing removing from a list from front'''
        my_list = ['a','b','c',0,1,2,3,4]
        LL2 = LinkedList(my_list)
        starting_len = 8
        for i in range(starting_len+1):
            old_head = LL2.get_head()
            if i < 7:
                self.assertEqual(LL2.remove_first(),old_head)
                starting_len -=1
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),my_list[i+1])
                self.assertEqual(LL2.get_tail(),4)
            elif i==7:
                self.assertEqual(LL2.remove_first(),old_head)
                starting_len -=1
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),None)
                self.assertEqual(LL2.get_tail(),None)
            else:
                with self.assertRaises(RuntimeError):
                    LL2.remove_first()
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),None)
                self.assertEqual(LL2.get_tail(),None)

    def test_remove_last(self):
        '''testing removing from a LL from end'''
        my_list = ['a','b','c',0,1,2,3,4]
        LL2 = LinkedList(my_list)
        starting_len = 8
        for i in range(starting_len+1):
            old_tail = LL2.get_tail()
            new_tail = my_list[starting_len-2]
            if i < 7:
                self.assertEqual(LL2.remove_last(),old_tail)
                starting_len -=1
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),'a')
                self.assertEqual(LL2.get_tail(),new_tail)
            elif i==7:
                self.assertEqual(LL2.remove_last(),old_tail)
                starting_len -=1
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),None)
                self.assertEqual(LL2.get_tail(),None)
            else:
                with self.assertRaises(RuntimeError):
                    LL2.remove_first()
                self.assertEqual(len(LL2),starting_len)
                self.assertEqual(LL2.get_head(),None)
                self.assertEqual(LL2.get_tail(),None)




unittest.main()
