import threading

def merge_sort(arr):
    if len(arr) <=1:
        return arr
    mid= len(arr)//2
    left=arr[:mid]
    right=arr[mid:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

def merge(left,right):
    i,j = 0,0
    merged = []
    while i<len(left) and j<len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    if i<len(left):
        merged.extend(left[i:])
    if(j<len(right)):
        merged.extend(right[j:])
    return merged

def multi_threading(arr, num_threads):
    size= len(arr)//num_threads
    sublists= [arr[i:i+size] for i in range(0,len(arr),size)]
    threads=[]
    sorted_sublists=[]
    for sublist in sublists:
        thread = threading.Thread(target=lambda sublist:sorted_sublists.append(merge_sort(sublist)), args=(sublist,))
        thread.start()
        threads.append(thread)
       
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    merged=sorted_sublists[0]
    for i in range(1,len(sorted_sublists)):
        merged=merge(merged,sorted_sublists[i])
        
    return merged

           
input_list = [4,5,8,3,0,5,3,9,4,3]
num_threads = 2
print('Original List:', input_list )
sorted_list = multi_threading(input_list, 5)
print('Sorted list:', sorted_list)

