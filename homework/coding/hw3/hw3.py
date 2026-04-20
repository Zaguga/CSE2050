import random
import time

def generate_lists(size):
    '''generates 2 random lists of length size'''
    list1 = random.sample(range(size*2),size)
    list2 = random.sample(range(size*2),size)
    return list1, list2

def find_common(list1,list2):
    '''Returns the number of common numbers between two lists without using collections'''
    num = 0                     #1
    for i in list1:             #n*
        if i in list2:           #n*
            num += 1              #2
    return num                  #1
                                # 1 + 2n^2 + 1  = 2n^2 + 2 = O(n^2)

def find_common_efficient(list1, list2):
    '''Returns the number of common numbers between two lists using collections'''
    list1_set = set(list1)                      #n
    list2_set = set(list2)                      #n
    common = list1_set.intersection(list2_set)  #n  
    return len(common)                          #1
                                                #3n +1 = O(n)

def measure_time():
    '''measures the time of the two functions printing a data frame of the results'''
    sizes = [10,20,100,1000,10000,20000] 
    fc = []
    fce = []
    for i in sizes:
        L1, L2 = generate_lists(i)
        start = time.time()
        find_common(L1, L2)
        stop = time.time()
        fc.append(stop-start)
        start = time.time()
        find_common_efficient(L1, L2)
        stop = time.time()
        fce.append(stop-start)
    
    #table formatting
    print("List Size     find_common Time (s)     find_common_efficient Time (s)")
    print("---------     --------------------     ------------------------------")
    for j in range(len(sizes)):
        print(f"{sizes[j]:<9}     {fc[j]:<20}     {fce[j]:<30}")


#to run measure_time normally not through test class
measure_time()

