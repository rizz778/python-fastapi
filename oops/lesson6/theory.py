# Inheritance (class Car(Vehicle):) works well for 1–2 levels when something truly IS-A type of another thing.

# But when building services (like CheckoutService or ParkingLotService), a service needs multiple pluggable behaviors: a pricing rule, a storage repo, and a notifier. Instead of inheriting from all of them, compose them—store them as attributes passed into __init__:

class CheckoutService:
    def __init__(self, discount, notifier):   # injected dependencies!
        self._discount = discount
        self._notifier = notifier


# Defining Interfaces in Python: ABC vs. Protocol

# Python doesn't have an interface keyword like Java or C#. Instead, you have two ways to define a contract:

from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, amount: int) -> int:
        ...

class FlatDiscount(DiscountStrategy):
    def __init__(self, off: int) -> None:
        self.off = off

    def apply(self, amount: int) -> int:
        return max(0, amount - self.off)




# Use from typing import Protocol (similar to TypeScript interface). Any class that defines the matching method signature satisfies the contract without needing to inherit from it:

from typing import Protocol

class Notifier(Protocol):
    def send(self, message: str) -> None: ...

class InMemoryNotifier:       # Notice: does NOT inherit from Notifier!
    def __init__(self) -> None:
        self.messages: list[str] = []

    def send(self, message: str) -> None:
        self.messages.append(message)

class CheckoutService:
    def __init__(self, discount: DiscountStrategy, notifier: Notifier) -> None:
        self._discount = discount
        self._notifier = notifier

    def pay(self, amount: int) -> int:
        final_amount = self._discount.apply(amount)
        self._notifier.send(f"Paid {final_amount}")
        return final_amount