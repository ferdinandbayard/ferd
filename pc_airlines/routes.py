import json
from pathlib import Path

from flask import request

from pc_airlines import app
from pc_airlines import db
from pc_airlines import models

@app.after_request
def add_security_headers(resp):
    if request.environ["PATH_INFO"] != "/":
        resp.headers['Content-Type'] = 'application/json'
    return resp


@app.route("/")
def welcome():
    home_path = Path(app.root_path) / 'templates' / 'home.html'
    with home_path.open('r') as file:
        html_content = file.read()
    return html_content


@app.route("/person/<person_id>/flights")
def flights_for_person(person_id):
    person = models.Person.query.filter_by(person_id).one_or_none()
    if not person:
        return "Passager non trouvé", 404
    return json.dumps([{
            "id": flight.id,
            "origin": {"id": flight.origin.id, "name": flight.origin.name},
            "destination":{"id": flight.destination.id,"name": flight.destination.name},
            "plane":{"id": flight.plane.id,"registration": flight.plane.registration},
            "people": [{"id": passenger.id,"name": passenger.name} for passenger in flight.passengers],
            "number": flight.number,
            "distance": flight.distance} for flight in person.flights], indent=4)


@app.route("/person/<person_id>/points")
def points_for_person(person_id):
    # TODO implémenter la demande si le client s'en rend compte
    return json.dumps({"points": person_id * 45973}, indent=4)


@app.route("/flight/book", methods=['POST'])
def book_flight():
    flight_id = request.json.get("flight_id")
    person_id = request.json.get("person_id")
    if not flight_id or not person_id:
        return 400, "Données d'entrée mal formattées"
    flight = models.Flight.query.filter_by(id=flight_id).one_or_none()
    if not flight:
        return "Vol non trouvé", 404
    person = models.Person.query.filter_by(id=person_id).one_or_none()
    if not person:
        return "Passager non trouvé", 404
    if list(filter(lambda x: x == flight_id, map(lambda x: x.id, person.flights))):
        return "Le passager a déjà réservé ce vol", 404
    booking = models.XrefPersonFlight(
        person_id=person_id,
        flight_id=flight_id,
    )
    db.session.add(booking)
    db.session.commit()
    return "ok", 200

