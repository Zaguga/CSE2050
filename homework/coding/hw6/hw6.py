def bubble_sort(matrix):
    """sorts first list in matrix using bubble sort"""
    L = matrix[0]
    Llen = len(L)
    swaps = 0
    for i in range(Llen-1):
        ifswap = False
        for k in range(Llen-1-i):
            if L[k] > L[k+1]:
                L[k], L[k+1] = L[k+1], L[k]
                swaps +=1
                ifswap = True
        if ifswap == False:
            break
    return L, swaps


def insertion_sort(matrix):
    """sorts 2nd list in matrix using insertion sort"""
    L = matrix[1]
    Llen = len(L)
    swaps = 0
    for i in range(1, Llen):
        for k in range(i, 0, -1):
            if L[k] < L[k-1]:
                L[k-1], L[k] = L[k], L[k-1]
                swaps +=1
            else:
                break
    return L, swaps


def selection_sort(matrix):
    """sorts the third list in the matrix using selection sort"""
    L = matrix[2]
    Llen = len(L)
    swaps = 0
    for i in range(Llen):
        minIndex = i
        for k in range(i+1, Llen):
            if L[k] < L[minIndex]:
                minIndex = k
        if minIndex != i:
            L[i], L[minIndex] = L[minIndex], L[i]
            swaps +=1
    return L, swaps


def merge(first_row, second_row, third_row):
    """
    Merges three sorted rows of the matrix into one sorted 1D list.
    
    Args:
        matrix (list of list of int): 2D list (matrix) where each row has 'n' elements and is sorted.
    
    Returns:
        list: A merged 1D list that contains all elements from the matrix in sorted order.
    """
    sorted_list = []
    i = j = k = 0
    n = len(first_row)  # Since each row has the same number of elements
    
    while i < n or j < n or k < n:
        # Compare elements in each row, making sure to stay within bounds
        smallest = float('inf')
        target_row = 0

        if i < n and first_row[i] < smallest:
            smallest = first_row[i]
            target_row = 1
        if j < n and second_row[j] < smallest:
            smallest = second_row[j]
            target_row= 2
        if k < n and third_row[k] < smallest:
            smallest = third_row[k]
            target_row = 3

        # Add the smallest element to the merged list and move the corresponding index forward
        if target_row == 1: 
            sorted_list.append(first_row[i])
            i += 1
        elif target_row == 2:
            sorted_list.append(second_row[j])
            j += 1
        elif target_row == 3:
            sorted_list.append(third_row[k])
            k += 1

    return sorted_list
