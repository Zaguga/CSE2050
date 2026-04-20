
class Node:
    def __init__(self, item, link = None):
        '''Instantiates a Node object'''
        self.item = item
        self.link = link

    def __repr__(self):
        '''Node tostring'''
        return f'Node({self.item})'
    

class LinkedList:
    def __init__(self, items = None):
        '''Instantiates LinkedList object'''
        self._head = None
        self._tail = None
        self._len = 0
        if items is not None:
            for item in items:
                self.add_last(item)

    def __len__(self):
        '''returns length of LL'''
        return self._len

    def get_head(self):
        '''returns head of LL'''
        if self._len != 0:
            return self._head.item
        else:
            return None
    
    def get_tail(self):#changed checks to check len
        '''returns tail of LL'''
        if self._len != 0:
            return self._tail.item
        else:
            return None
    
    def add_first(self, item = None):
        '''adds to linked list from front'''
        firstnode = Node(item)
        if self._head is not None:
            firstnode.link = self._head
            self._head = firstnode
        else:
            self._head = firstnode
            self._tail = firstnode
        self._len +=1

    def add_last(self, item = None):
        '''adds to linked list from end'''

        # create node
        # set "next"
        # move self.tail pointer
        lastnode = Node(item)
        if self._head is not None:
            self._tail.link = lastnode
            self._tail = lastnode
        else:
            self._head = lastnode
            self._tail = self._head
        self._len +=1

    def remove_first(self):
        '''removed from linked list from front'''
        if self._len != 0:
            lost_head = self._head
            self._head = self._head.link
            if self._head is None:
                self._tail = None
            self._len -= 1
            return lost_head.item
        else:
            raise RuntimeError

    def remove_last(self): #changed
        '''removed from end of LL'''
        if self._len !=0:
            current = self._head
            previous= None
            while current.link is not None:
                previous = current
                current = current.link
            if previous is not None: #new
                previous.link = None
            else: #new
                self._head = None #new
            self._len -= 1
            self._tail = previous
            return current.item
        else:
            raise RuntimeError






