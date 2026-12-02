# Lesson 1: Python Classes, Enums, Dataclasses & Exceptions

If you already know TypeScript, Java, or C++, Python OOP is very approachable once you map a few key idioms.

---

## 1. Classes & `self` (vs `this`)

- There is **no `new` keyword**—you instantiate by calling the class like a function: `spot = Spot(...)`.
- Instance methods always take `self` explicitly as the first parameter.
- Python has **no strict `private` keyword**:
  - `_name` = convention for internal/protected ("don't touch from outside").
  - `__init__` = constructor (runs after object creation).
  - Use `@property` for read-only computed attributes or validation without writing `get_x()` / `set_x()` Java-style boilerplate.

```python
class Wallet:
    def __init__(self, owner: str, balance_cents: int = 0) -> None:
        if balance_cents < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self._balance_cents = balance_cents

    @property
    def balance_cents(self) -> int:
        return self._balance_cents
```

---

## 2. `Enum` for Fixed States & Types (Critical in Machine Coding)

Never pass magic strings like `"CAR"` or `"PAID"` around in machine coding. Use `Enum` (or `StrEnum` in Python 3.11+).

```python
from enum import StrEnum

class VehicleType(StrEnum):
    BIKE = "BIKE"
    CAR = "CAR"
    TRUCK = "TRUCK"
```

---

## 3. `@dataclass` — Skip Boilerplate for Data/Domain Objects

Writing `__init__`, `__repr__`, and `__eq__` by hand for value objects and entities is noisy. `@dataclass` generates them automatically from type annotations.

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass(frozen=True)  # immutable value object (like Java record / TS readonly)
class Money:
    amount_cents: int
    currency: str = "USD"

@dataclass
class Ticket:
    ticket_id: str
    plate: str
    # NEVER write `tags: list[str] = []` (shared mutable default across all instances!)
    # ALWAYS use field(default_factory=...) for mutable defaults (list, dict, set, datetime.now)
    tags: list[str] = field(default_factory=list)
    issued_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
```

### Gotcha to Remember Forever
In Python, default arguments like `items: list[str] = []` are evaluated **once when the function/class is defined**, not on every call! Always use `field(default_factory=list)` in dataclasses (and `items: list[str] | None = None` in regular methods).

---

## 4. Custom Domain Exceptions

In machine coding (and FastAPI later), don't just raise generic `Exception("something failed")`. Define small, meaningful domain exceptions:

```python
class ParkingError(Exception):
    """Base error for the parking domain."""

class SpotOccupiedError(ParkingError):
    pass

class InvalidVehicleError(ParkingError):
    pass
```

Why? Later in FastAPI, an exception handler can catch `SpotOccupiedError` and cleanly map it to HTTP `409 Conflict` without your domain classes knowing anything about HTTP!

---

## Your Task

Open [`exercise.py`](./exercise.py) and implement the `TODO` sections, then run:

```powershell
python -m unittest 01_python_oop/01_dataclasses_and_models/test_exercise.py -v
```
