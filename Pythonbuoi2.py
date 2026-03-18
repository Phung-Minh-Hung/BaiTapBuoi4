#1 nhập vào một số nguyên, kiểm tra xem số đó là số âm, dương hay bằng 0 và in kết quả tương ứng
a = int(input("nhập vào số nguyên:"))
if a < 0:
    print("số nguyên vừa nhập là số âm")
else:
    print("số nguyên vừa nhập là số dương")
#2 nhập vào tuổi của một người, nếu người đó từ 18 tuổi trở lên thì in "Adult", ngược lại in "Minor".
b = int(input("nhập vào số tuổi:"))
if b < 18:
    print("Minor")
else:
    print("Adult")
#3 nhập vào một số thực, chuyển nó thành số nguyên và in kết quả.
f = float(input("nhập vào một số thực:"))
print("số nguyên là:",int(f))
#4 nhập vào một số nguyên từ người dùng, nếu không phải số nguyên thì in ra thông báo lỗi "Please 
try:
    c = int(input("Nhập vào một số nguyên: "))
    print("Bạn đã nhập:", c)
except ValueError:
    print("Please enter a valid number")
#5 Viết hàm kiểm tra xem một số có phải là số nguyên tố hay không
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
n = int(input("Nhập số nguyên: "))
if is_prime(n):
    print("Là số nguyên tố")
else:
    print("Không phải số nguyên tố")
#6 khai báo một danh sách và sử dụng hàm len() để in ra số phần tử trong danh sách.
my_list = [1, 2, 3, 4, 5]
print(len(my_list))
#7 khai báo một danh sách số và sử dụng hàm max() để in ra giá trị lớn nhất trong danh sách
print("số trong danh sách cao nhất",max(my_list))
#8 tạo một danh sách các số, sau đó thêm một số mới vào cuối danh sách và in kết quả
my_list.append(6)
print(my_list)
#9 Tạo một danh sách chứa tên của 5 người, in ra tên thứ ba trong danh sách
my_ple = ["Khải","Tả","Chiêng","Dúi","Hanibal"]
print(my_ple[2])
#10 Tạo một dictionary chứa thông tin tên và tuổi của một người, in ra tên và tuổi của người đó
nguoi = {"Ten":"Hà","Tuoi":39}
print(nguoi["Ten"])
print(nguoi["Tuoi"],"tuổi")
#11 Tạo một dictionary chứa tên các học sinh và điểm của họ, in ra điểm của một học sinh cụ thể
Stu = {"Hương":9,"Hà": 8,"Ly":9,"Hoàng":7,"Minh":10}
print(Stu["Hương"],"điểm")
#12 dùng vòng lặp for để in ra các số từ 1 đến 10.
for i in range (1,10) :
    print(i)
    i += 1
#13 dùng vòng lặp while để in ra các số chẵn từ 0 đến 20
count = 0
while count <= 20:
    print("số chẵn là", count)
    count += 2
