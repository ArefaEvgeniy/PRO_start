from abc import ABC, abstractmethod


class Coffee(ABC):
    @abstractmethod
    def get_cost(self):
        pass

    @abstractmethod
    def get_description(self):
        pass


class SimpleCoffee(Coffee):
    def get_cost(self):
        return 50

    def get_description(self):
        return "Звичайна кава"


class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self._coffee = coffee

    def get_cost(self):
        return self._coffee.get_cost()

    def get_description(self):
        return self._coffee.get_description()


class MilkDecorator(CoffeeDecorator):
    def get_cost(self):
        return self._coffee.get_cost() + 15

    def get_description(self):
        return self._coffee.get_description() + ", молоко"


class SyrupDecorator(CoffeeDecorator):
    def get_cost(self):
        return self._coffee.get_cost() + 10

    def get_description(self):
        return self._coffee.get_description() + ", сироп"


class CreamDecorator(CoffeeDecorator):
    def get_cost(self):
        return self._coffee.get_cost() + 20

    def get_description(self):
        return self._coffee.get_description() + ", вершки"


coffee = SimpleCoffee()
print(coffee.get_cost())
print(coffee.get_description())
print("--------------------")

coffee = MilkDecorator(coffee)
print(coffee.get_cost())
print(coffee.get_description())
print("--------------------")

coffee = CreamDecorator(coffee)
print(coffee.get_cost())
print(coffee.get_description())
print("--------------------")
