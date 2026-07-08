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
    return json.dumps([{
        "id": flight.id,
        "origin": {"id": flight.origin.id, "name": flight.origin.name},
        "destination":{"id": flight.destination.id,"name": flight.destination.name},
        "plane":{"id": flight.plane.id,"registration": flight.plane.registration},
        "people": [{"id": person.id,"name": person.name} for person in models.Person.query.all() if flight.id in [flight.id for flight in person.flights]],
        "number": flight.number,
        "distance": flight.distance}
        for flight in models.Person.query.filter(models.Person.id == person_id).all()[0].flights], indent=4)


@app.route("/person/<person_id>/points")
def points_for_person(person_id):
    # TODO implémenter la demande si le client s'en rend compte
    return json.dumps({"points": person_id * 45973}, indent=4)


@app.route("/flight/book", methods=['POST'])
def book_flight():
    flight = models.Flight.query.filter_by(id=request.json["flight_id"]).one_or_none()
    if flight:
        person = models.Person.query.filter_by(id=request.json["person_id"]).one_or_none()
        if person := models.Person.query.filter_by(id=request.json["person_id"]).one_or_none():
            if not list(filter(lambda x: x == request.json["flight_id"], map(lambda x: x.id, person.flights))):
                booking = models.XrefPersonFlight(
                    person_id=request.json["person_id"],
                    flight_id=request.json["flight_id"],
                )
                db.session.add(booking)
                db.session.commit()
                return "ok", 200
    return "Vol ou passager non trouvé", 404

