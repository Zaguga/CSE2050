from entry import Entry

class Heap:
    def __init__(self):
        """Initializes an empty heap."""
        self._L = []
        self._idx = dict() #dict(item: index), update each time item is moved

    def __len__(self):
        """Returns number of items in the heap."""
        return len(self._L)

    def __iter__(self):
        """Yields minimum entry until the heap is empty using remove_min()"""
        while len(self) > 0:
            yield self.remove_min()

    def idx_parent(self, idx):
        """Index of the parent node in the heap."""
        if idx == 0:
            return None
        if idx > 0:
            return (idx-1)//2
        #use the i formulas to find the indexs

    def idx_left(self, idx):
        """Index of the left child node in the heap."""
        if 2*idx + 1 > len(self._L)-1:
            return None
        else:
            return 2*idx + 1
    
    def idx_right(self, idx):
        """Index of the right child node in the heap."""
        if 2*idx + 2 > len(self._L)-1:
            return None
        else:
            return 2*idx + 2

    def idx_min_child(self, idx):
        """Returns the minimum child index of the given node."""
        left = self.idx_left(idx)
        right = self.idx_right(idx)
        if left is None and right is None:
            return None
        if right is None:
            return left
        if left is None:
            return right
    # both exist: pick the smaller priority
        return left if self._L[left] < self._L[right] else right
        
    def insert(self, item, priority): #updating dictionary here
        """Insert new item into min heap"""
        new_entry = Entry(item, priority)
        self._L.append(new_entry)
        self._idx[item] = len(self._L) - 1
        self._upheap(len(self._L) - 1) #upheap the new entry

    def remove_min(self): #updating dictionary here
        """Remove and return the minimum item from the min heap."""
        if not self._L:
            raise IndexError("Heap is empty")
        self._swap(0, -1)
        min_entry = self._L.pop()
        del self._idx[min_entry.item]
        if self._L:
            self._downheap(0)
        return min_entry

    def change_priority(self, item, priority):
        """Change the priority of an item in the heap."""
        if item not in self._idx:
            raise KeyError("Item not found in heap")
        idx = self._idx[item]
        entry = self._L[idx]
        old_priority = entry.priority
        entry.priority = priority
        if priority < old_priority:
            self._upheap(idx)
        else:
            self._downheap(idx)
        return self._idx[item] #should return the new entry's new index after (if necessary) upheap/downheap

    def _swap(self, i, j): #only move the index of items in this method, updating the dictionary here
        """swaping two items in heap"""
        self._L[i], self._L[j] = self._L[j], self._L[i]
        self._idx[self._L[i].item] = i
        self._idx[self._L[j].item] = j

    def _upheap(self, idx):
        """upheap the item at index idx to min heap order"""
        L = self._L
        parent = self.idx_parent(idx)
        if idx > 0 and L[idx] < L[parent]:
            self._swap(idx, parent)
            self._upheap(parent) #question what is parent here? is it the updated new parent index?

    def _downheap(self, idx):
        """downheap the item at index idx to min heap order"""
        L = self._L
        min_child = self.idx_min_child(idx)
        if min_child is not None and L[min_child] < L[idx]:
            self._swap(idx, min_child)
            self._downheap(min_child)

    @staticmethod
    def heapify(entries):
        """creates and returns a heap out of a passed in list of entry objects"""
        h = Heap()
        h._L = list(entries)  # copy in all the Entry objects
        h._idx = {e.item: i for i, e in enumerate(h._L)}
    # downheap every non‐leaf, from the last parent back to 0
        for i in reversed(range(len(h._L) // 2)):
            h._downheap(i)
        return h