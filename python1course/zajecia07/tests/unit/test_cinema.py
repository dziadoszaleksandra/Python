import pytest
from zajecia06.cinema import (
    CinemaHall,
    SeatOccupiedError,
    UserAlreadyHasReservationError,
    InvalidCancellationError,
    NoFreeSeatsError,
)


def test_reserve_seat():
    hall = CinemaHall()
    hall.reserve("A1", "Jan")
    assert hall.get_reservation("A1") == "Jan"


def test_user_already_has_reservation():
    hall = CinemaHall()
    hall.reserve("A1", "Jan")
    with pytest.raises(UserAlreadyHasReservationError):
        hall.reserve("A2", "Jan")


def test_cancel_reservation():
    hall = CinemaHall()
    hall.reserve("A1", "Jan")
    hall.cancel("A1", "Jan")
    assert hall.get_reservation("A1") is None


def test_cancel_wrong_user():
    hall = CinemaHall()
    hall.reserve("A1", "Jan")
    with pytest.raises(InvalidCancellationError):
        hall.cancel("A1", "Anna")


@pytest.mark.parametrize(
    "seat,user,exception",
    [
        ("A1", "Jan", None),
        ("A1", "Anna", None),
        ("Z9", "Jan", ValueError),
    ],
    ids=["valid_seat", "overwrite_seat", "invalid_seat"],
)
def test_reservation_parametrized(seat, user, exception):
    hall = CinemaHall()
    hall.reserve("A1", "Piotr")

    if exception:
        with pytest.raises(exception):
            hall.reserve(seat, user)
    else:
        hall.reserve(seat, user)
