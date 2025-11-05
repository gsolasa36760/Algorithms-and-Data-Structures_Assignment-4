"""Building a max heap by arranging elements so that each parent is greater than its children.
Extracting the largest element and placing it at the end while keeping the remaining part as a heap.
Repeating the process of swapping and adjusting until all elements are in ascending order.
Ensuring efficient sorting by maintaining the heap property and reducing comparisons through structured organization.
"""


# Creating a function to move the largest value down the heap to keep the heap order
def sift_down(arr, start, end):
    root = start
    while True:
        child = 2 * root + 1
        swap = root

        # Checking if left child is larger than root
        if child <= end and arr[child] > arr[swap]:
            swap = child

        # Checking if right child is larger than the current largest
        if child + 1 <= end and arr[child + 1] > arr[swap]:
            swap = child + 1

        # Breaking if root is already the largest
        if swap == root:
            break

        # Swapping the root with the largest child
        arr[root], arr[swap] = arr[swap], arr[root]
        root = swap


# Creating a function to build a max heap from an unordered list
def heapify(arr):
    length = len(arr)
    # Starting from the last parent node and moving upwards
    for i in range(length // 2 - 1, -1, -1):
        sift_down(arr, i, length - 1)


# Creating a function to perform heapsort
def heapsort(arr):
    # Building a max heap from the input array
    heapify(arr)
    end = len(arr) - 1

    # Repeating the process to extract the maximum and rebuild the heap
    while end > 0:
        # Moving the largest value to the end
        arr[0], arr[end] = arr[end], arr[0]
        end -= 1
        # Restoring the heap property for the remaining elements
        sift_down(arr, 0, end)

    # Returning the sorted array
    return arr


# Testing the heapsort function with an example list
data = [12, 11, 13, 5, 6, 7]
print("Original list:", data)
heapsort(data)
print("Sorted list:", data)
