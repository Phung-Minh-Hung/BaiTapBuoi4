#Validate email: Viết regex kiểm tra email hợp lệ. Gợi ý: cần kiểm tra có @, có dấu . sau tên miền, phần đuôi phải có ít nhất 2 ký tự
import re
#emails = re.findall(r"[\w.]+@[\w]+\.[\w.]+",text)  
emails_pattern = r'\b[\w.%+-]+@[\w.-]+\.[a-zA-Z]{2,}\b'
email = "hungphungminh5@gmail.com"
email_0 = re.findall(emails_pattern, email)

print(email_0)
#2 rích xuất số điện thoại: Cho một đoạn văn bản hỗn hợp, extract tất cả số điện thoại. Gợi ý: số VN thường có dạng 0xxx-xxxxxx hoặc +84xxxxxxxxx
text = "0332395618 và +84332395618"
phone_pattern = r'(\d{4}-\d{3}-\d{3}|\+84\d{9})'
phone = re.findall(phone_pattern,text)
print(phone,text)

#3 Tìm từ có 5-10 ký tự. Gợi ý: dùng \b\w{5,10}\b
text = "ở đây bán bánh mỳ nghiện yummyyy"
word_regex = r'\b\w{5,10}\b'

long_words = re.findall(word_regex, text)
print(long_words)