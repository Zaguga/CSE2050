import time

def time_function(func, args, n_trials=10):
    """returns the number of seconds to run func with args"""
    n_trials = n_trials
    trials = []
    for i in range(n_trials):
        start_time = time.time()
        func(args)
        end_time = time.time()
    trials.append(end_time - start_time)
    return min(trials)
    
def time_function_flexible(f, args, n_trials=10):
    """unpacks tuple of args"""
    n_trials = n_trials
    trials = []
    for i in range(n_trials):
        start_time = time.time()
        f(*args)
        end_time = time.time()
    trials.append(end_time - start_time)
    return min(trials)

if __name__ == '__main__':
    # Some tests to see if time_function works
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t2 = time_function(test_func, L2)

    print("t(L1) = {:.3g} ms".format(t1*1000))
    print("t(L2) = {:.3g} ms".format(t2*1000))