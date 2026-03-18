#Khai báo biến và in giá trị:
x = 10; print(x)
#Cộng hai số
a,b =( int(input("nhập số nguyên a:")), int(input("nhập số nguyên b:")) ); print("tổng hai số là:",a+b)
#So sánh hai số
a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))

if a > b:
    print("a lớn hơnb")
elif a < b:
    print("a nhỏ hơn b")
else:
    print("Hai số bằng nhau")

# Sử dụng kiểu float

pi = 3.14 ; print(pi)

#Kiểm tra số chẵn hay lẻ
n = float(input("nhập số n để kiểm tra:"))

print("chẵn" if n % 2 == 0 else "lẻ")
# diện tích hình vuông
canh = float(input("cạnh hình vuông:")) ; print(canh * canh)
#Nhập và tính tổng
z, v ,b =( int(input("nhập số nguyên thứ nhất:")), int(input("nhập số nguyên thứ hai:")),int(input("nhập số nguyên c:")) ); print("tổng  là:",z + v +b)

#Sử dụng chuỗi
name = input("Nhập tên: ")
print(f"Hello, {name}")

#Chuyển đổi kiểu dữ liệu
a = input("Nhập một số: ")
a = int(a)

print("Giá trị sau khi chuyển:", a)
print("Kiểu dữ liệu:", type(a))

#kiểm tra số âm hay dương
n = float(input("Nhập một số: "))

if n > 0:
    print("Số dương")
elif n < 0:
    print("Số âm")
else:
    print("Số bằng 0")

