#Sorting Algorithms
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2] 
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

nhap = input("Nhập các số trong mảng: ")
mang = [int(x) for x in nhap.split()]
print("Thứ tự từ bé đến lớn là:", quick_sort(mang))