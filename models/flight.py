from models.pilot import Pilot
from models.plane import Plane
from datetime import datetime
from dataclasses import dataclass

@dataclass
class Flight:
    def __init__(self,
                 plane: Plane,
                 pilot: Pilot,
                 origin,
                 destination,
                 depart,
                 arrive,
                 distance_km):
        self.plane = plane
        self.pilot = pilot
        self.origin = origin
        self.destination = destination
        self.depart = depart
        self.arrive = arrive
        self.distance_km = distance_km

        pilot.assign_flight(self)
        plane.assign_flight(self)

    def conflicts_with(self, other: "Flight"):
        latest_start = max(self.depart, other.depart)
        earliest_end = min(self.arrive, other.arrive)
        return latest_start < earliest_end

    def cost(self):
        return self.plane.cost_per_km * self.distance_km