def idx_left(L, idx, right):
    """return the index of the left child of idx, or None
if that is not less than right"""
    if 2*idx + 1 < right:
        return 2*idx + 1
    else:
        return None

def idx_right(L, idx, right):
    """return the index of the right child of idx, or
None if that is not less than right"""
    if 2*idx + 2 < right:
        return 2*idx + 2
    else:
        return None

def idx_max_child(L, idx, right):
    """return the index of the max child of idx,
or None if that is not less than right"""
    left = idx_left(L, idx, right)
    right = idx_right(L, idx, right)
    if left is None:
        return None
    elif right is None:
        return left
    else:
        if L[left] > L[right]:
            return left
        else:
            return right
    
def swap(L, i, j):
    """swaps the items at indices i and j"""
    L[i], L[j] = L[j], L[i]
    
def downheap(L, idx, right): #completely autocompleted
    """repeatedly downheaps the item at index idx until the array is heap-ordered
from idx:right, excluding the item at index right"""
    while True:
        max_child = idx_max_child(L, idx, right)
        if max_child is None:
            break
        if L[idx] < L[max_child]:
            swap(L, idx, max_child)
            idx = max_child
        else:
            break

def heapsort(L): #completely autocompled
    """implements the heapsort algorithm:
–Create a max-heap in O(n).
–Until L is a sorted array:
∗ Swap the max item with the end of the heap
∗ Decrement the length of the heap-portion of L by 1
∗ Downheap until the heap-portion of L is heap-ordered
"""
    # Create a max-heap in O(n)
    for i in range(len(L)//2, -1, -1):
        downheap(L, i, len(L))
    # Until L is a sorted array
    for i in range(len(L)-1, 0, -1):
        swap(L, 0, i) # Swap the max item with the end of the heap
        downheap(L, 0, i) # Downheap until the heap-portion of L is heap-ordered
    return L
