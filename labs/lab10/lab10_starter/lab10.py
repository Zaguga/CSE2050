class Entry:
    """A class to represent an entry in a priority queue"""
    def __init__(self, item, priority):
        self.item = item
        self.priority = priority

    def __lt__(self, other):
        return self.priority < other.priority

    def __eq__(self, other):
        return (self.item == other.item) and (self.priority == other.priority)
    

class PQ_UL:
    def __init__(self, entries=None):
        """Initializes an empty priority queue"""
        self._list = []
        if entries:
            for entry in entries:
                self.insert(entry.item, entry.priority)
    def __len__(self):
        """Returns the number of items in the priority queue"""
        return len(self._list)
    def insert(self, item, priority):
        """Inserts an item into the priority queue"""
        entry = Entry(item, priority)
        self._list.append(entry)
    def find_min(self):
        """Returns the item with the minimum priority"""
        min_entry = min(self._list, key=lambda entry: entry.priority)
        return min_entry
    def remove_min(self):
        """Removes and returns the item with the minimum priority"""
        min_entry = self.find_min()
        self._list.remove(min_entry)
        return min_entry


class PQ_OL:
    def __init__(self, entries=None):
        """Initializes an empty priority queue"""
        self._list = []
        if entries:
            for entry in entries:
                self.insert(entry.item, entry.priority)
    def __len__(self):
        """Returns the number of items in the priority queue"""
        return len(self._list)
    def insert(self, item, priority):
        """Inserts an item into the priority queue"""
        entry = Entry(item, priority)
        self._list.append(entry)
        self._list.sort(key=lambda task: task.priority, reverse=True)#should sort list by the objects priority variable in order of greatest to least to make removing min o(1)
    def find_min(self):
        """Returns the item with the minimum priority"""
        return self._list[-1]
    def remove_min(self):
        """Removes and returns the item with the minimum priority"""
        min_entry = self.find_min()
        self._list.remove(min_entry)
        return min_entry