class Pilot:
    def __init__(self, name):
        self.name = name
        self.flights = []

    def assign_flight(self, flight):
        if any(f.conflicts_with(flight) for f in self.flights):
            raise ValueError('Flight conflicts')
        self.flights.append(flight)