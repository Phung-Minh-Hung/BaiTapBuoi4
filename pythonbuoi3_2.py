#Tìm tổng của một mảng bằng đệ quy
def tinh_tong(arr):
    if len(arr) == 0:
        return 0

    return arr[0] + tinh_tong(arr[1:])

mang = [1, 2, 3, 4]
ket_qua = tinh_tong(mang)
print(f"Tổng của mảng là: {ket_qua}")
#kiểm tra chuỗi đối xứng (Palindrome) bằng đệ quy. Viết hàm đệ quy để kiểm tra xem chuỗi có giống nhau khi đọc ngược không
def tim_max(arr):
    if len(arr) == 1:
        return arr[0] 

    max_cua_phan_con_lai = tim_max(arr[1:])

    if arr[0] > max_cua_phan_con_lai:
        return arr[0]
    else:
        return max_cua_phan_con_lai
nhap = input("Nhập các số trong mảng: ")
mang = [int(x) for x in nhap.split()]
print("Số lớn nhất là:", tim_max(mang))