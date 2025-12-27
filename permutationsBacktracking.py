def swapping(arr,i, j):
    arr[i], arr[j] = arr[j], arr[i]
    
def recursive_permutations(i, arr, resultant):
    if i == len(arr):
        resultant.append(arr[:])
        return
    
    for j in range(i, len(arr)):
        swapping(arr, i, j)
        recursive_permutations((i + 1), arr, resultant)
        swapping(arr, j, i)
        
def permutations(arr):
    resultant = []
    recursive_permutations(0, arr, resultant)
    return resultant

arr = [4, 5, 6]
res = permutations(arr)
print(res)