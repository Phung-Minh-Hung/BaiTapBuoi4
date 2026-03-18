import time, random

def bubble(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def merge_fast(arr):
    return sorted(arr)

data = [random.randint(1, 1000) for _ in range(2000)]

t1 = time.time()
bubble(data.copy())
print(f"Bubble Sort: {time.time() - t1:.4f}s")


t2 = time.time()
merge_fast(data.copy())
print(f"Merge Sort:  {time.time() - t2:.4f}s")