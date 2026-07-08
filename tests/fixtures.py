import pytest

from pc_airlines import db
from pc_airlines import models


@pytest.fixture
def flight_fixture():
    plane = models.Plane(registration="AZERTYUIOP")
    db.session.add(plane)
    airport1 = models.Airport(name="departure")
    db.session.add(airport1)
    airport2 = models.Airport(name="arrival")
    db.session.add(airport2)
    flight = models.Flight(
        origin=airport1,
        destination=airport2,
        plane=plane,
        number="number",
        distance=750,
    )
    db.session.add(flight)
    db.session.commit()
    return flight


@pytest.fixture
def person_fixture():
    person = models.Person(name="person")
    db.session.add(person)
    db.session.commit()
    return person
