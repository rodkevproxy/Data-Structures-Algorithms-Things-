# New merge sort 
# Split the array into individual halfs until we dont have anymore elements to split, first we sort the first half of the values 
# or more or less 
# Base code for mergesort

int[] mergeSort(int[] arr, int s, int e){
    if (e - s + 1 <= 1)
        return arr

    m = (s + e) / 2
    mergeSort(arr, s, m)
    mergeSort(arr, m + 1, e)

    merge(arr, s, m, e)

    return arr
}

#Need to check the understanding
# This problem lands on two branch recursion  
# 

