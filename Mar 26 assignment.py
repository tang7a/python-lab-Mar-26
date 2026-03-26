def linearSearch(arr, targetVal):
    for i in range(len(arr)):
        if arr[i] == targetVal:
            return i
    return -1

mylist = ["banana", "orange", "apple", "grape"]
x = "apple"

result = linearSearch(mylist, x)

if result != -1:
    print("Found at index", result)
else:
    print("-1")
    
def countOccurrences(arr, targetVal):
    count = 0
    for i in range(len(arr)):
        if arr[i] == targetVal:
            count += 1
    return count

mylist = [1, 2, 3, 2, 4, 2, 5]
x = 2

result = countOccurrences(mylist, x)
print("Count:", result)

def nameSearch(arr, targetVal):
    for i in range(len(arr)):
        if arr[i] == targetVal:
            return "Found"
    return "Not Found"

mylist = ["Alice", "Bob", "Charlie"]
x = "Bob"

result = nameSearch(mylist, x)
print(result)

def findAllIndices(arr, targetVal):
    indices = []
    for i in range(len(arr)):
        if arr[i] == targetVal:
            indices.append(i)
    return indices

mylist = [1, 2, 3, 2, 4, 2, 5]
x = 2

result = findAllIndices(mylist, x)
print("Indices:", result)

