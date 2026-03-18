# Kiểm tra số nguyên tố
x = int(input("nhập vào 1 số nguyên:"))
if x <= 1 :
    print("không phải số nguyên tố")
else:
    for i in range(1,x):
        if x % i == 0:
            print("không phải số nguyên tố")
            break
        else:
            print("là số nguyên tố ")
# giải phương trình bậc 2
a = float(input("nhập vào số a trong ax**2+bx+c=0:"))       
b = float(input("nhập vào số b trong ax**2+bx+c=0:")) 
c = float(input("nhập vào số c trong ax**2+bx+c=0:")) 
delta = b**2 - 4*a*c
if delta <0:
    print("phương trình vô nghiệm")
elif delta ==0 :
    x = -(b)/(2*a)
    print("Phương trình có nghiệm kép là:",x)
else:
    x1 = (-b + delta**(1/2))/(2*a)
    x2 = (-b - delta**(1/2))/(2*a)
    print("Phương trình có 2 nghiệm là:",x1,x2)

# Tính giai thừa
n = int(input("nhập n để tính giai thừa n!:"))
giaithua = 1
for i in range (1,n+1):
    giaithua *= i
print(giaithua)