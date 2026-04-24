from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING: # для избежания цикличных зависимостей
    from models.flight import Flight

class Plane(ABC):
    def __init__(self, identifier, cost_per_km):
        self.identifier = identifier
        self.cost_per_km = cost_per_km
        self.flights = []

    def assign_flight(self, flight: "Flight"):
        if any(f.conflicts_with(flight) for f in self.flights):
            raise ValueError('Flight conflicts')
        self.flights.append(flight)

    @abstractmethod
    def plane_type(self):
        pass


class PassengerPlane(Plane):
    def __init__(self, identifier, cost_per_km: int, seats: int):
        super().__init__(identifier, cost_per_km)
        self.seats = seats

    def plane_type(self):
        return "Passenger"


class CargoPlane(Plane):
    def __init__(self, identifier, cost_per_km: int, capacity_kg: int):
        super().__init__(identifier, cost_per_km)
        self.capacity_kg = capacity_kg

    def plane_type(self):
        return "Cargo"