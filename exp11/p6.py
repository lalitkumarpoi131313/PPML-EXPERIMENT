# find the minimum element of nuber using recartion
def find_min(arr, n):

    if n == 1:
        return arr[0]
    
    
    min_of_rest = find_min(arr, n - 1)
    
    return arr[n - 1] if arr[n - 1] < min_of_rest else min_of_rest

numbers = [7, 3, 9, 1, 6]
result = find_min(numbers, len(numbers))
print("Minimum element is:", result)