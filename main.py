class Car:
    def __init__(self, name,model, color, year_of_creation):
        self.name = name
        self.model = model
        self.color = color
        self.year_of_creation = year_of_creation
    
    def __str__(self):
        return "car object"

class Main:
    def __init__(self):
        self.list_of_cars = []
    
    def add_car(self):
       # Getting car data from inputs
       name = input("Name of car?:")
       model = input("Model of car?:")
       color = input("Color of car?:")
       year_of_creation = input("Year of creation?:")

       # Creating an instance or object of a car
       car = Car(name, model, color, year_of_creation)

       # Add car object or instance into car lists
       self.list_of_cars.append(car)

       print(f"{"~~" * 32}\n{name} added to car list.\n{"~~" * 32}")
    
    def view_cars(self):
        # if not self.list_of_cars:
        if len(self.list_of_cars) == 0:
            print(f"{"~~" * 32}\nThere are no cars in the list.\n{"~~" * 32}")
            return
        
        print(
            "~~" * 32
        )
    
        
        for index, car in enumerate (self.list_of_cars):
            print(f"{index + 1}. Name:{car.name}, Model: {car.model}, Color: {car.color}, Year of creation: {car.year_of_creation}")

        print(
            "~~" * 32
        )
    
    def delete_a_car(self):
        # List the cars
        while True:
            self.view_cars()

            index = input("What car do you want to delete?(write a number): ")

            # Solve the validation rule yourself

            self.list_of_cars.pop(int(index) - 1)

            print("Car removed out of the list.")
            break
                
            






    def run(self):
        while True:
            menu = input("1. Add a car: \n2. View cars\n3. Delete a car. \n4. Exit. \nChoose an option(1|2|3|4) ")

            match menu:
                case "1":
                    self.add_car()
                case "2":
                    self.view_cars()
                case "3":
                    self.delete_a_car()
                case "4":
                    break


main = Main()
main.run()