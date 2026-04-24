from datetime import datetime


class FlightRepository:
    def __init__(self, planes, pilots):
        self._flights = []
        self._planes = planes
        self._pilots = pilots

    def add(self, flight):
        for f in self._flights:
            if f.plane is flight.plane and self._overlaps(f, flight.depart, flight.arrive):
                raise ValueError(f'Самолет {flight.plane.identifier} занят в это время')
            if f.pilot is flight.pilot and self._overlaps(f, flight.depart, flight.arrive):
                raise ValueError(f'Пилот {flight.pilot.name} занят в это время')
        self._flights.append(flight)

    def get_all(self):
        return list(self._flights)

    def available_planes(self, window_start: datetime, window_end: datetime):
        return[
            p for p in self._planes
            if not any(f.plane is p and self._overlaps(f, window_start, window_end) for f in self._flights)
        ]

    def available_pilots(self, window_start: datetime, window_end: datetime):
        return[
            p for p in self._pilots
            if not any(f.pilot in p and self._overlaps(f, window_start, window_end) for f in self._flights)
        ]


    @staticmethod
    def _overlaps(flight, window_start: datetime, window_end: datetime) -> bool:
        return max(flight.depart, window_start) < min(flight.arrive, window_end)