def solve_puzzle(L):
    """Returns True(False) if a given board is (is not) solveable"""
    return _solve_puzzle(L, idx=0, visited=set())

def _solve_puzzle(L, idx, visited: set):
    '''recursively find solution to circular board both CW and CCW'''
    if idx == len(L)-1: return True #solvable case
    elif idx in visited: return False #unsolvable case
    else: #recursive case
        visited.add(idx)
        idx_cw = (idx+L[idx]) % len(L)
        idx_ccw = (idx-L[idx]) % len(L)
    if _solve_puzzle(L, idx_cw, visited) or _solve_puzzle(L, idx_ccw, visited):
        return True
    else:
        return False