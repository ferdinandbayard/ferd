HEADERS = {"Content-type": "application/json", "Accept": "application/json"}


def test_book_flight(client, flight_fixture, person_fixture):
    data = {
        "person_id": person_fixture.id,
        "flight_id": flight_fixture.id,
    }
    response = client.post("/flight/book", headers=HEADERS, json=data)
    assert response.status_code == 200


def test_book_flight_ko(client):
    data = {
        "person_id": 0,
        "flight_id": 0,
    }
    response = client.post("/flight/book", headers=HEADERS, json=data)
    assert response.status_code == 404
