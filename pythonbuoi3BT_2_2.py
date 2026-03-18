#   2. Viết một decorator kiểm tra quyền truy cập trước khi thực thi một hàm. (Kiểm tra biến is_admin trước khi chạy hàm. Nếu không có quyền, 
#   in thông báo từ chối.)

is_admin = False
def admin_required(func):
    def wrapper(*args,**kwargs):
        if is_admin:
            return(func(*args,**kwargs))
        else:
            print("không có quyền truy cập")
    return wrapper
@admin_required
def back_flip():
    print("đang kiểm tra và xóa")
back_flip()