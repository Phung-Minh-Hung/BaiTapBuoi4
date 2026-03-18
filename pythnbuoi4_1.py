class book:
    def __init__(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year
    def display_info(self):
        print(f" Tên sách:{self.title}")
        print(f"   Tác giả: {self.author}")
        print(f"   Năm XB: {self.year}")
        print("-" * 30)
book1 = book("dạy con làm giàu","Robert.kiyosaki",2022)
book2 = book("Python","trinh hieu",2023)

book1.display_info()
book2.display_info()