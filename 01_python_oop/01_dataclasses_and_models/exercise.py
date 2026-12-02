"""
Lesson 1 Exercise: Domain Modeling for a Parking Lot (Pure Python OOP)

Goal:
Practice Pythonic Enums, @dataclass, @property, validation, and custom exceptions
by modeling the core entities of a Parking Lot system.

Run tests with:
    python -m unittest 01_python_oop/01_dataclasses_and_models/test_exercise.py -v
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum


# 1. TODO: Define custom domain exceptions
#    - ParkingError(Exception): base domain error
#    - SpotOccupiedError(ParkingError): raised when parking in an occupied spot
#    - SpotEmptyError(ParkingError): raised when vacating an already empty spot
#    - IncompatibleVehicleError(ParkingError): raised when vehicle doesn't fit spot


# 2. TODO: Define VehicleType(StrEnum) with members: BIKE, CAR, TRUCK
#    and SpotSize(StrEnum) with members: SMALL, MEDIUM, LARGE


# 3. TODO: Define an immutable (@dataclass(frozen=True)) Vehicle class with:
#    - license_plate: str
#    - vehicle_type: VehicleType
#    Add a __post_init__ method that:
#      - strips whitespace and uppercases license_plate (hint: object.__setattr__(self, "license_plate", ...))
#      - raises ValueError if the cleaned license_plate is empty


# 4. TODO: Define a ParkingSpot class (regular class or @dataclass) with:
#    - spot_id: str
#    - size: SpotSize
#    - _vehicle: Vehicle | None = None (internal state)
#    Methods & Properties:
#    - @property def is_occupied(self) -> bool
#    - @property def current_vehicle(self) -> Vehicle | None
#    - def can_fit(self, vehicle: Vehicle) -> bool
#        Rules:
#          BIKE  fits in SMALL, MEDIUM, LARGE
#          CAR   fits in MEDIUM, LARGE
#          TRUCK fits in LARGE only
#    - def park(self, vehicle: Vehicle) -> None
#        Raises SpotOccupiedError if already occupied.
#        Raises IncompatibleVehicleError if vehicle cannot fit.
#        Otherwise assigns vehicle to spot.
#    - def vacate(self) -> Vehicle
#        Raises SpotEmptyError if spot is empty.
#        Otherwise clears the spot and returns the vacated Vehicle.


# 5. TODO: Define a @dataclass ParkingTicket with:
#    - ticket_id: str
#    - spot_id: str
#    - license_plate: str
#    - entry_time: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
#    - exit_time: datetime | None = None
#    - tags: list[str] = field(default_factory=list)
#    Add a method `close(self, exit_time: datetime | None = None) -> None`
#    that sets exit_time (defaulting to current UTC time if None).
#    Raises ValueError if exit_time < entry_time.
