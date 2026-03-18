class Vehicle :
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print(f"{self.brand} {self.model} ({self.year})")
class Car(Vehicle):
    def __init__(self,brand,model,year,num_doors):
        super().__init__(brand,model,year)
        self.num_doors = num_doors
    def display_info(self):
        super().display_info()
        print(f"Loại: Ô tô , Số cửa: {self.num_doors}")
class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type     

    def display_info(self):
        super().display_info()
        print(f"Loại: Xe đạp , Kiểu: {self.bike_type}")
my_car = Car("Volvo", "XC90", 2026, 4)
my_bike = Bike("Giant", "Touring", 2023, "Road")
Vehicle = [my_car,my_bike]
for x in Vehicle:
    x.display_info()
    print("-"*20)
   