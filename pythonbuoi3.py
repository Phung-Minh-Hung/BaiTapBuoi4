# phần 1:
#Tính giai thừa bằng đệ quy.
def giai_thua(n):
    if n == 0 or n == 1: 
        return 1
    return n * giai_thua(n - 1)
#tìm số Fibonacci thứ n bằng đệ quy
def fibonacci(n):
    if n <= 1: 
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
#Đảo ngược chuỗi bằng đệ quy
def dao_nguoc(s):
    if len(s) == 0:
        return s
    return dao_nguoc(s[1:]) + s[0] 

print("giai thừa là:",giai_thua(4))
print(fibonacci(7))
print(dao_nguoc("python"))