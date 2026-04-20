def trib(k):
    '''returns kths value of tribonacci sequence'''
    return _trib(k, dict())
def _trib(k, solved):
    '''calculates the kth value of tribonacci sequence'''
    if k in solved:
        return solved[k]
    else:
        if k==1 or k==2:
            solved[k] = 0
            return 0
        elif k==3:
            solved[k] = 1
            return 1
        else:
            solved[k] = _trib(k-3,solved) + _trib(k-2,solved) + _trib(k-1,solved)
            return solved[k]
    