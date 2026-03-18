#   3. Viết một decorator để ghi log đầu vào và đầu ra của một hàm.(Dùng *args, **kwargs trong wrapper để log tất cả tham số và giá trị trả về.
def logger_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Log: Đang chạy hàm '{func.__name__}'")
        print(f"Tham số đầu vào: args={args}, kwargs={kwargs}")
        
        result = func(*args, **kwargs) 
        
        print(f"Giá trị trả về: {result}")
        print("Kết thúc Log")
        return result
    return wrapper

@logger_decorator
def tinh_tong(a, b):
    return a + b

tinh_tong(10, 20)