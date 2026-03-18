import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()  # Bấm giờ bắt đầu
        result = func(*args, **kwargs) # Chạy hàm gốc
        end_time = time.time()    # Bấm giờ kết thúc
        print(f"Thời gian thực thi của {func.__name__}: {end_time - start_time:.4f} giây")
        return result
    return wrapper

@timer_decorator
def xuly_lau():
    time.sleep(1.5) # Giả lập hàm chạy mất 1.5 giây

xuly_lau()