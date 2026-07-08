from pc_airlines import db
from pc_airlines import models


def test_flights_for_person(client, flight_fixture, person_fixture):
    flight_fixture.passengers.append(person_fixture)
    db.session.commit()

    response = client.get("/person/%s/flights" % person_fixture.id)
    assert response.status_code == 200
    expected = [
        {
            "id": 1,
            "origin": {"id": 1, "name": "departure"},
            "destination": {"id": 2, "name": "arrival"},
            "plane": {"id": 1, "registration": "AZERTYUIOP"},
            "people": [{"id": 1, "name": "person"}],
            "number": "number",
            "distance": 750,
        }
    ]
    assert response.json == expected
