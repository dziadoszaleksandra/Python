class NoFreeSeatsError(Exception):
    pass

class SeatOccupiedError(Exception):
    pass

class UserAlreadyHasReservationError(Exception):
    pass

class InvalidCancellationError(Exception):
    pass

class CinemaHall:
    def __init__(self, rows=5, seats_per_row=5):
        self.seats = {}
        for row in range(rows):
            for seat in range(1, seats_per_row + 1):
                key = f"{chr(65 + row)}{seat}"
                self.seats[key] = None

    def reserve(self, seat=None, user=None):
        if user in self.seats.values():
            raise UserAlreadyHasReservationError(f"Użytkownik {user} ma już rezerwację.")
        if seat is not None:
            if seat not in self.seats:
                raise ValueError(f"Miejsce {seat} nie istnieje.")
            if self.seats[seat] is not None:
                raise SeatOccupiedError(f"Miejsce {seat} jest już zajęte.")
            self.seats[seat] = user
            return seat
        for s, u in self.seats.items():
            if u is None:
                self.seats[s] = user
                return s
        raise NoFreeSeatsError("Brak wolnych miejsc w sali.")

    def cancel(self, seat, user):
        if seat not in self.seats:
            raise ValueError(f"Miejsce {seat} nie istnieje.")
        if self.seats[seat] != user:
            raise InvalidCancellationError(f"Nie można anulować rezerwacji dla użytkownika {user} na miejscu {seat}.")
        self.seats[seat] = None

    def show_seating(self):
        for seat, user in sorted(self.seats.items()):
            status = user if user is not None else "wolne"
            print(f"{seat}: {status}")
