def max_ones(a,array_size): 
    max_count = 0
    current_count = 0

    for i in range(array_size):
        if a[i] == 1: 
            current_count += 1
            max_count = max(max_count, current_count)
           
        else:
            current_count = 0

    return max_count 


array = [1,0,1,0,1,0,1,0,1,0] 
array_size = len(array) 
print("Maximum number of consecutive 1s is:", max_ones(array, array_size))