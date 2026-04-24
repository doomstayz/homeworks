from datetime import datetime
from models.airport import Airport
from models.pilot import Pilot
from models.plane import PassengerPlane, CargoPlane
from models.flight import Flight


def print_flight_summary(flight):
    print(f"  Рейс из {flight.origin.code} в {flight.destination.code}")
    print(f"  Пилот: {flight.pilot.name}")
    print(f"  ID самолёта: {flight.plane.identifier} ({flight.plane.plane_type()})")
    print(f"  Отправление: {flight.depart.strftime('%Y-%m-%d %H:%M')}")
    print(f"  Прибытие:   {flight.arrive.strftime('%Y-%m-%d %H:%M')}")
    print(f"  Расстояние:  {flight.distance_km} km")
    print(f"  Цена:      ${flight.cost()}")
    print("-" * 40)


def main():
    JFK = Airport("JFK", "New York")
    LAX = Airport("LAX", "Los Angeles")
    ORD = Airport("ORD", "Chicago")

    alice = Pilot("Alice")
    bob = Pilot("Bob")

    passenger_plane = PassengerPlane("PX001", cost_per_km=120, seats=180)
    cargo_plane = CargoPlane("CX002", cost_per_km=150, capacity_kg=20000)

    fmt = "%Y-%m-%d %H:%M"

    try: # пробуем добавить в расписание рейсы
        flight1 = Flight(
            plane=passenger_plane,
            pilot=alice,
            origin=JFK,
            destination=LAX,
            depart=datetime.strptime("2025-06-01 08:00", fmt),
            arrive=datetime.strptime("2025-06-01 12:00", fmt),
            distance_km=4000
        )

        flight2 = Flight(
            plane=cargo_plane,
            pilot=alice,
            origin=LAX,
            destination=ORD,
            depart=datetime.strptime("2025-06-01 14:00", fmt),
            arrive=datetime.strptime("2025-06-01 17:00", fmt),
            distance_km=2800
        )

        flight3 = Flight(
            plane=passenger_plane,
            pilot=alice,
            origin=ORD,
            destination=JFK,
            depart=datetime.strptime("2025-06-01 10:00", fmt),
            arrive=datetime.strptime("2025-06-01 13:00", fmt),
            distance_km=3000
        )
    except ValueError as e: # обработка ошибки при конфликте расписания
        print(f"Не удалось добавить рейс: {e}")

    try:
        flight4 = Flight(
            plane=passenger_plane,
            pilot=bob,
            origin=ORD,
            destination=JFK,
            depart=datetime.strptime("2025-06-01 10:00", fmt),
            arrive=datetime.strptime("2025-06-01 13:00", fmt),
            distance_km=3000
        )
    except ValueError as e:
        print(f"Не удалось добавить рейс: {e}")

    print("\n--- Расписание полётов ---\n")
    for flight in passenger_plane.flights + cargo_plane.flights:
        print_flight_summary(flight)


if __name__ == "__main__":
    main()