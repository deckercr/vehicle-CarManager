import os
import sys
import random

class CarManager:

    all_cars = {}
    total_cars = 0

    def __init__(self, _id, _make, _model, _year, _mileage, services = False):

        self.carid:str              = _id
        self.make:str               = _make
        self.model:str              = _model
        self.year:int               = _year
        self.mileage:int            = _mileage
        self.services:list[dict]    = services if services is not None else []

    @property
    def id(self):  # Getter for id
        return self.car_id
    
    @id.setter
    def id(self, new_id):
        self.car_id = new_id
    def generate_id(self):
        return f"{self.make}.{self.model}.{self.year}.{random.randint(0, 100)}"
    
    @property
    def make(self):
        return self._make
    
    @make.setter
    def make(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("The make must not be an empty string")
        self._make = value
    
    @property
    def model(self):
        return self._model
    
    @model.setter
    def model(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("The model must not be an empty string")
        self._model = value
    
    @property
    def year(self):
        return self._year
    
    @year.setter
    def year(self, value):
        if not isinstance(value, int) or not value.strip():
            raise ValueError("The year must not be an empty integer")
        self._year = value

    @property
    def mileage(self):
        return self._mileage
    
    @mileage.setter
    def mileage(self, value):
        if not isinstance(value, int) or not value.strip():
            raise ValueError("The make must not be an empty integer")
        self._mileage
    
    @property
    def services(self):
        return self.services
    
    @services.setter
    def services(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("The make must not be an empty string")
        self.services = value

    @classmethod
    def add_car(cls):

        print("Add a new car")

        CarManager.make = input("Enter the car make: ")

        clear_screen()

        CarManager.model = input("Enter the car model: ")

        added_car = f"{CarManager.make} {CarManager.model}"

        clear_screen()

        CarManager.year = int(input(f"Enter the year of the {added_car}: "))

        clear_screen()

        CarManager.mileage = int(input(f"Enter the mileage of the {added_car}: "))

        clear_screen()

        CarManager.services = input(f"What services do you need done on your {added_car}: ")

        clear_screen()

        CarManager.id = f"{CarManager.make}.{CarManager.model}.{CarManager.year}.{random.randint(100, 1000)}"

        print(f"The cars id number is: {CarManager.id}\nThe car is a {CarManager.make} {CarManager.model} \nYear: {CarManager.year}\nCar Mileage: {CarManager.mileage}\nServices needed: {CarManager.services}")

        user_input = input("Is this correct? (Y) or (N): ").lower()

        if user_input == "n":
            clear_screen()
            CarManager.add_car()
        if user_input == "y":
            clear_screen()
            car_to_be_added = [
                CarManager.id, 
                CarManager.make, 
                CarManager.model, 
                CarManager.year, 
                CarManager.mileage,
                CarManager.services
            ]
            print(car_to_be_added)
            cls.all_cars.update(car_to_be_added)
            print(cls.all_cars)


def clear_screen():
    if sys.platform.startswith('win32'):
        # For Windows
        os.system('cls')
    else:
        # For Linux, macOS, and other Unix-like systems
        os.system('clear')

def display_menu():

    clear_screen()

    print("----  WELCOME  ----")
    print("1. Add a car")
    print("2. View all cars")
    print("3. View total number of cars")
    print("4. See a car's details")
    print("5. Service a car")
    print("6. Update mileage")
    print("7. Quit")

def main():

    while True:
        display_menu()
        choice = input("Please enter an option: ")
        clear_screen()
        if choice == "1":
            CarManager.add_car()
            return
        if choice == "2":
            print("choice two")
            return
        if choice == "3":
            print("choice three")
            return
        if choice == "4":
            print("choice four")
            return
        if choice == "5":
            print("choice five")
            return
        if choice == "6":
            print("choice six")
            return
        if choice == "7":
            print("choice seven")
            return
        else:
            print("Please enter a choice between 1 and 7")

main()


        


