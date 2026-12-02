import unittest
from datetime import datetime, timedelta, timezone

from exercise import (
    IncompatibleVehicleError,
    ParkingError,
    ParkingSpot,
    ParkingTicket,
    SpotEmptyError,
    SpotOccupiedError,
    SpotSize,
    Vehicle,
    VehicleType,
)


class TestLesson1DomainModels(unittest.TestCase):
    def test_exception_hierarchy(self) -> None:
        self.assertTrue(issubclass(SpotOccupiedError, ParkingError))
        self.assertTrue(issubclass(SpotEmptyError, ParkingError))
        self.assertTrue(issubclass(IncompatibleVehicleError, ParkingError))

    def test_vehicle_normalization_and_immutability(self) -> None:
        v = Vehicle("  ka-01-ab-1234 ", VehicleType.CAR)
        self.assertEqual(v.license_plate, "KA-01-AB-1234")
        with self.assertRaises(Exception):
            v.license_plate = "OTHER"  # type: ignore[misc]

    def test_vehicle_empty_plate_raises(self) -> None:
        with self.assertRaises(ValueError):
            Vehicle("   ", VehicleType.BIKE)

    def test_spot_compatibility_rules(self) -> None:
        small = ParkingSpot("S1", SpotSize.SMALL)
        medium = ParkingSpot("M1", SpotSize.MEDIUM)
        large = ParkingSpot("L1", SpotSize.LARGE)

        bike = Vehicle("B1", VehicleType.BIKE)
        car = Vehicle("C1", VehicleType.CAR)
        truck = Vehicle("T1", VehicleType.TRUCK)

        self.assertTrue(small.can_fit(bike))
        self.assertFalse(small.can_fit(car))
        self.assertFalse(small.can_fit(truck))

        self.assertTrue(medium.can_fit(bike))
        self.assertTrue(medium.can_fit(car))
        self.assertFalse(medium.can_fit(truck))

        self.assertTrue(large.can_fit(bike))
        self.assertTrue(large.can_fit(car))
        self.assertTrue(large.can_fit(truck))

    def test_park_and_vacate_lifecycle(self) -> None:
        spot = ParkingSpot("M1", SpotSize.MEDIUM)
        car = Vehicle("CAR-1", VehicleType.CAR)

        self.assertFalse(spot.is_occupied)
        self.assertIsNone(spot.current_vehicle)

        spot.park(car)
        self.assertTrue(spot.is_occupied)
        self.assertEqual(spot.current_vehicle, car)

        with self.assertRaises(SpotOccupiedError):
            spot.park(Vehicle("CAR-2", VehicleType.CAR))

        removed = spot.vacate()
        self.assertEqual(removed, car)
        self.assertFalse(spot.is_occupied)
        self.assertIsNone(spot.current_vehicle)

        with self.assertRaises(SpotEmptyError):
            spot.vacate()

    def test_incompatible_vehicle_raises(self) -> None:
        spot = ParkingSpot("S1", SpotSize.SMALL)
        with self.assertRaises(IncompatibleVehicleError):
            spot.park(Vehicle("T-99", VehicleType.TRUCK))

    def test_ticket_default_factory_and_close(self) -> None:
        t1 = ParkingTicket("T1", "S1", "KA-01")
        t2 = ParkingTicket("T2", "S2", "KA-02")
        t1.tags.append("VIP")
        self.assertEqual(t2.tags, [])

        with self.assertRaises(ValueError):
            t1.close(t1.entry_time - timedelta(minutes=5))

        exit_dt = t1.entry_time + timedelta(hours=2)
        t1.close(exit_dt)
        self.assertEqual(t1.exit_time, exit_dt)


if __name__ == "__main__":
    unittest.main()
