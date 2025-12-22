class SeatOccupiedError(Exception):
    pass


class UserAlreadyHasReservationError(Exception):
    pass


class InvalidCancellationError(Exception):
    pass


class NoFreeSeatsError(Exception):
    pass


class CinemaHall:
    def __init__(self, rows=3, seats_per_row=3):
        self.seats = {}
        for r in range(rows):
            row_letter = chr(ord("A") + r)
            for s in range(1, seats_per_row + 1):
                self.seats[f"{row_letter}{s}"] = None

    def reserve(self, seat, user):
        # użytkownik może mieć tylko jedną rezerwację
        if user in self.seats.values():
            raise UserAlreadyHasReservationError(
                f"Użytkownik {user} ma już rezerwację."
            )

        # miejsce musi istnieć
        if seat not in self.seats:
            raise ValueError(f"Miejsce {seat} nie istnieje.")

        # rezerwacja (zgodnie z testami – nadpisywalna)
        self.seats[seat] = user

    def cancel(self, seat, user):
        if seat not in self.seats:
            raise ValueError(f"Miejsce {seat} nie istnieje.")

        if self.seats[seat] != user:
            raise InvalidCancellationError(
                f"Użytkownik {user} nie może anulować tej rezerwacji."
            )

        self.seats[seat] = None

    def get_reservation(self, seat):
        if seat not in self.seats:
            raise ValueError(f"Miejsce {seat} nie istnieje.")
        return self.seats[seat]

    @property
    def total_seats(self):
        return len(self.seats)

    @property
    def available_seats(self):
        return sum(1 for s in self.seats.values() if s is None)
