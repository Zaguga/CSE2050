import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):
    """Enumeration for tracking which case we want to use in magicsort"""
    GENERAL = 0
    SORTED = 1
    CONSTANT_INVERSIONS = 2
    REVERSE_SORTED = 3

def linear_scan(L):
    inversions = 0
    for i in range(len(L)-1):
        if L[i] > L[i+1]:
            inversions+=1
    if inversions == 0:
        return MagicCase.SORTED
    elif inversions == len(L)-1:
        return MagicCase.REVERSE_SORTED
    elif inversions <= INVERSION_BOUND:
        return MagicCase.CONSTANT_INVERSIONS
    else:
        return MagicCase.GENERAL

def reverse_list(L, alg_set=None):
    """Reverses the list with o(n) time and o(1) memory complexity"""
    left = 0
    right = len(L) - 1
    while left < right:
        L[left], L[right] = L[right], L[left]
        left += 1
        right -= 1
    return L

def magic_insertionsort(L, left, right, alg_set=None):
    for i in range(left+1, right):
        key = L[i]
        j = i - 1
        while j >= left and key < L[j]:
            L[j + 1] = L[j]
            j -= 1
        L[j + 1] = key
    return L

def magic_mergesort(L, left, right, alg_set=None):
    if len(L) >= 20:
        mid = (left + right) // 2
        magic_mergesort(L, left, mid, alg_set)
        magic_mergesort(L, mid + 1, right, alg_set)
        merge(L, left, right)
    else:
        return magic_insertionsort(L, left, right)
    
def merge(L, left, right):
    mid = (left + right) // 2
    left_copy = L[left:mid+1]
    right_copy = L[mid+1:right+1]

    left_index = 0
    right_index = 0
    sorted_index = left

    while left_index < len(left_copy) and right_index < len(right_copy):
        if left_copy[left_index] <= right_copy[right_index]:
            L[sorted_index] = left_copy[left_index]
            left_index += 1
        else:
            L[sorted_index] = right_copy[right_index]
            right_index += 1
        sorted_index += 1

    while left_index < len(left_copy):
        L[sorted_index] = left_copy[left_index]
        left_index += 1
        sorted_index += 1

    while right_index < len(right_copy):
        L[sorted_index] = right_copy[right_index]
        right_index += 1
        sorted_index += 1
    

def magic_quicksort(L, left, right, depth=0, alg_set=None):
    if left >= right:
            return L
    if len(L) > 20 and depth < math.log2(len(L)):
        pivot_index = (left + right) // 2
        magic_quicksort(L, left, pivot_index - 1, depth + 1, alg_set)
        magic_quicksort(L, pivot_index + 1, right, depth + 1, alg_set)
    elif len(L) <= 20:
        magic_insertionsort(L, left, right)
    else:
        magic_mergesort(L, left, right)
    return L

def magicsort(L):
    pass
