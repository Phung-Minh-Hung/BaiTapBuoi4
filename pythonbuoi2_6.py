import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)

print(heapq.heappop(heap))
#Heap short
import heapq

arr = [4, 1, 7, 3, 8]
heapq.heapify(arr)

sorted_arr = []
while arr:
    sorted_arr.append(heapq.heappop(arr))

print(sorted_arr)
# stack
stack = []

stack.append(1)
stack.append(2)
stack.append(3)

print(stack.pop())
print(stack)
# hàng đợi
from collections import deque

queue = deque()

queue.append(1)
queue.append(2)
queue.append(3)

print(queue.popleft())
print(queue)
#9 mảng băm từ dic
hash_table = {}

hash_table["a"] = 10
hash_table["b"] = 20

print(hash_table)
#10 tần suất xuất hiện
arr = [1, 2, 2, 3, 3, 3, 4]

count = {}

for num in arr:
    count[num] = count.get(num, 0) + 1

max_num = max(count, key=count.get)

print("Số xuất hiện nhiều nhất:", max_num)