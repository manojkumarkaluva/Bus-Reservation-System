import random

class Bus:
    def __init__(self, bus_id, route, departure_time, fare, total_seats=20):
        self.bus_id = bus_id
        self.route = route
        self.departure_time = departure_time
        self.fare = fare
        self.total_seats = total_seats
        # Dictionary mapping seat_number (1 to total_seats) -> Ticket ID (or None if empty)
        self.seats = {i: None for i in range(1, total_seats + 1)}

    def available_seats_count(self):
        return sum(1 for occupant in self.seats.values() if occupant is None)

    def display_seat_map(self):
        print(f"\n--- Seat Map for Bus {self.bus_id} ({self.route}) ---")
        print("Legend: [O] Available   [X] Booked\n")
        for i in range(1, self.total_seats + 1):
            status = "O" if self.seats[i] is None else "X"
            print(f"{i:2d}:[{status}]", end="  ")
            # Create a visual aisle after every 2 seats, and a new row after 4 seats
            if i % 4 == 2:
                print("   ", end="")
            elif i % 4 == 0:
                print()
        print("\n" + "-" * 40)


class ReservationSystem:
    def __init__(self):
        self.buses = {}
        self.bookings = {}  # ticket_id -> booking details dict
        self._load_sample_buses()

    def _load_sample_buses(self):
        sample_buses = [
            Bus("B101", "Hyderabad -> Bengaluru", "08:00 PM", 1200, 20),
            Bus("B102", "Hyderabad -> Vijayawada", "06:30 AM", 650, 20),
            Bus("B103", "Hyderabad -> Chennai", "09:15 PM", 1500, 16),
        ]
        for bus in sample_buses:
            self.buses[bus.bus_id] = bus

    def view_buses(self):
        print("\n" + "=" * 68)
        print(f"{'ID':<8} {'Route':<28} {'Departure':<12} {'Fare':<8} {'Seats Left'}")
        print("=" * 68)
        for bus in self.buses.values():
            print(
                f"{bus.bus_id:<8} {bus.route:<28} {bus.departure_time:<12} "
                f"₹{bus.fare:<7} {bus.available_seats_count()}/{bus.total_seats}"
            )
        print("=" * 68)

    def book_ticket(self):
        self.view_buses()
        bus_id = input("\nEnter Bus ID to book (e.g., B101): ").strip().upper()
        if bus_id not in self.buses:
            print("❌ Invalid Bus ID.")
            return

        bus = self.buses[bus_id]
        if bus.available_seats_count() == 0:
            print("❌ Sorry, this bus is completely full.")
            return

        bus.display_seat_map()
        try:
            seat_num = int(input(f"Enter seat number (1-{bus.total_seats}): "))
        except ValueError:
            print("❌ Please enter a valid number.")
            return

        if seat_num not in bus.seats:
            print("❌ Seat number out of range.")
            return

        if bus.seats[seat_num] is not None:
            print(f"❌ Seat {seat_num} is already booked. Please choose another.")
            return

        name = input("Enter Passenger Name: ").strip()
        if not name:
            print("❌ Name cannot be empty.")
            return

        phone = input("Enter Passenger Phone: ").strip()

        # Generate a unique Ticket ID
        ticket_id = f"TKT{random.randint(1000, 9999)}"
        while ticket_id in self.bookings:
            ticket_id = f"TKT{random.randint(1000, 9999)}"

        bus.seats[seat_num] = ticket_id
        self.bookings[ticket_id] = {
            "ticket_id": ticket_id,
            "bus_id": bus.bus_id,
            "route": bus.route,
            "departure": bus.departure_time,
            "seat_num": seat_num,
            "name": name,
            "phone": phone,
            "fare": bus.fare,
        }

        print("\n✅ Booking Confirmed!")
        self._print_ticket(self.bookings[ticket_id])

    def cancel_ticket(self):
        ticket_id = input("\nEnter Ticket ID to cancel (e.g., TKT1234): ").strip().upper()
        if ticket_id not in self.bookings:
            print("❌ Ticket ID not found.")
            return

        booking = self.bookings.pop(ticket_id)
        bus = self.buses[booking["bus_id"]]
        bus.seats[booking["seat_num"]] = None
        print(f"✅ Ticket {ticket_id} for {booking['name']} has been cancelled.")
        print(f"   Seat {booking['seat_num']} on Bus {bus.bus_id} is now available.")

    def view_bookings(self):
        if not self.bookings:
            print("\n📭 No active bookings found.")
            return

        print("\n--- Active Bookings ---")
        for booking in self.bookings.values():
            self._print_ticket(booking)

    def _print_ticket(self, b):
        print("-" * 38)
        print(f"Ticket ID : {b['ticket_id']}")
        print(f"Passenger : {b['name']} ({b['phone']})")
        print(f"Bus       : {b['bus_id']} | {b['route']}")
        print(f"Departure : {b['departure']} | Seat: {b['seat_num']}")
        print(f"Fare      : ₹{b['fare']}")
        print("-" * 38)

    def run(self):
        while True:
            print("\n=== BUS RESERVATION SYSTEM ===")
            print("1. View Available Buses")
            print("2. Book a Ticket")
            print("3. Cancel a Ticket")
            print("4. View All Bookings")
            print("5. Exit")

            choice = input("Select an option (1-5): ").strip()

            if choice == "1":
                self.view_buses()
            elif choice == "2":
                self.book_ticket()
            elif choice == "3":
                self.cancel_ticket()
            elif choice == "4":
                self.view_bookings()
            elif choice == "5":
                print("Thank you for using the Bus Reservation System. Goodbye!")
                break
            else:
                print("❌ Invalid option. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    app = ReservationSystem()
    app.run()