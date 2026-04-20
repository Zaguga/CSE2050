###############################################################################
# init, and repr  are implemented for you. You should implement the other     #
# methods recursively.                                                        #
###############################################################################
class Node:
    """Reucrsively implementes Linked List functionality"""
    def __init__(self, data, link=None):
        """Instantiates a new Node with given data"""
        self.data = data
        self.link = link

    def __repr__(self):
        """Returns string representation of node"""
        return f"Node({self.data})"
    
    def __len__(self):
        """Recursively calculates length of sublist starting at this node"""
        current_link = self.link
        if current_link is not None:
            L_len = 1 + current_link.__len__()
            return L_len
        if current_link is None:
            return 1
        
    def get_tail(self):
        """Recursively finds the data stored in the tail of this sublist"""
        current_link = self.link
        if current_link is not None:
            return current_link.get_tail() 
        if current_link is None:
            return self.data
    
    def add_last(self, data):
        """Recursively adds to end of this sublist"""
        current_link = self.link
        if current_link is not None:
            current_link.add_last(data)
        if current_link is None:
            new = Node(data)
            self.link = new

    def total(self):
        """Recusrively adds all items"""
        current = self.link
        if current is None:
            return self.data
        if current is not None:
            return self.data + current.total()
    
    def remove_last(self):
        """Recursively removes last item in sublist
            Returns a tuple of (new_head, data). The new_head is the
            new head of this sublist after removing the tail.

            OUTPUT
            ------
            new_head, tail_data
                * new_head: Node or None
                    The new link for whatever node called this function
                
                * tail_data: Any
                    The data that was found in the tail node
        """
        current = self.link
        if current is None:
            tail_data = self.data
            return None, tail_data
        if current is not None:
            new_head, tail_data = current.remove_last()
            self.link = new_head #reason we need to relink is because we have to work our way back down the call stack from recusion with each one having a return, question, why couldn't we just have the return the taildata and call it a day?
            return self, tail_data

    def reverse(self, prev):
        """Recursively reverse list"""
        current = self.link
        if current is None:
            original_tail = self
            self.link = prev
            return original_tail
        else:
            new_head = self.link.reverse(self) #passes down the new head
            self.link = prev
            return new_head

