class Entry:
    def __init__(self, item, priority):
        """Initializes an Entry object with the given item and priority."""
        self.item = item
        self.priority = priority

    def __eq__(self, other):
        """Checks if two entry objects are equal based on their priority."""
        return self.priority == other.priority
    
    def __lt__(self, other):
        """Checks if an entry object's priority is less than another's."""
        return self.priority < other.priority

    def __le__(self, other):
        """Checks if an entry object's priority is less than or equal to another's."""
        return self.priority <= other.priority

    def __repr__(self):
        """String representation of the Entry object."""
        return f"Entry(item={self.item}, priority={self.priority})"
