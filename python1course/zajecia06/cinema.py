from zajecia07.utils.logging import get_logger

logger = get_logger(__name__)


class SeatOccupiedError(Exception):
    pass


class SeatNotReservedError(Exception):
    pass


class UserAlreadyHasReservationError(Exception):
    pass


class CinemaHall:
    def __init__(self, rows="ABC", seats_per_row=5):
        self.seats = {
            f"{row}{num}": None
            for row in rows
            for num in range(1, seats_per_row + 1)
        }
        logger.debug(f"Utworzono salę kinową ({len(self.seats)} miejsc)")

    def reserve(self, seat: str, user: str):
        logger.debug(f"reserve(): seat={seat}, user={user}")

        if user in self.seats.values():
            logger.error(f"Użytkownik {user} ma już rezerwację")
            raise UserAlreadyHasReservationError(
                f"Użytkownik {user} ma już rezerwację."
            )

        if seat not in self.seats:
            logger.error(f"Miejsce {seat} nie istnieje")
            raise ValueError(f"Miejsce {seat} nie istnieje.")

        if self.seats[seat] is not None:
            logger.warning(f"Miejsce {seat} jest już zajęte")
            raise SeatOccupiedError(f"Miejsce {seat} jest już zajęte.")

        self.seats[seat] = user
        logger.info(f"Zarezerwowano miejsce {seat} dla {user}")

    def cancel(self, seat: str):
        logger.debug(f"cancel(): seat={seat}")

        if seat not in self.seats:
            logger.error(f"Miejsce {seat} nie istnieje")
            raise ValueError(f"Miejsce {seat} nie istnieje.")

        if self.seats[seat] is None:
            logger.warning(f"Miejsce {seat} nie jest zarezerwowane")
            raise SeatNotReservedError(
                f"Miejsce {seat} nie jest zarezerwowane."
            )

        user = self.seats[seat]
        self.seats[seat] = None
        logger.info(f"Anulowano rezerwację miejsca {seat} (użytkownik {user})")
