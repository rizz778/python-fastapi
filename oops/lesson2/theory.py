# Encapsulation

#python doesn't have a strict private method class
# private variables are denoted by _
# self.name public
# self._balance -> private method

# for getter functions
# use @property decorator in python

class Wallet:
    def __init__(self,balance):
        self._balance=balance
    
    @property
    def balance(self)->None:
        return self._balance



#@<name>.setter pair it with @property to implement setter function

class Thermostat:
    def __init__(self, celsius: float) -> None:
        # Assigning to self.celsius (no underscore) triggers the setter below!
        # That way, validation runs in ONE place (no duplicate checks in __init__).
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return (self._celsius * 9 / 5) + 32
