#   1. Viết một decorator đo thời gian thực thi của một hàm.( Import time, lưu thời điểm trước và sau khi gọi hàm, in ra hiệu số. Gợi ý: 
#   dùng time.time().)

import time
#1

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        Kq = func(*args, **kwargs)
        end_time = time.time()
        print(f"thời gian thực thi'{func.__name__}': {end_time - start_time:.4f} giây")
    return wrapper
@timer_decorator
def xuly_lau():
    time.sleep(10)
xuly_lau()




