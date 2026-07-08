import sqlalchemy as sa

from pc_airlines import db



class Person(db.Model):
    __tablename__ = "person"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, unique=False, nullable=False)


class Plane(db.Model):
    __tablename__ = "plane"
    id = db.Column(db.Integer, primary_key=True)
    registration = db.Column(db.String, unique=False, nullable=False)


class Airport(db.Model):
    __tablename__ = "airport"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, unique=False, nullable=False)

class Flight(db.Model):
    __tablename__ = "flight"
    id = db.Column(db.Integer, primary_key=True)
    origin_id = sa.Column(db.Integer, sa.ForeignKey("airport.id"), index=True, nullable=False)
    origin = sa.orm.relationship("Airport", foreign_keys=[origin_id], backref="departures")
    destination_id = sa.Column(db.Integer, sa.ForeignKey("airport.id"), index=True, nullable=False)
    destination = sa.orm.relationship("Airport", foreign_keys=[destination_id], backref="arivals")
    plane_id = sa.Column(db.Integer, sa.ForeignKey("plane.id"), index=True, nullable=False)
    plane = sa.orm.relationship("Plane", backref="flights")
    passengers = sa.orm.relationship(
        "Person", secondary="xref_person_flight", backref="flights"
    )
    number = db.Column(db.String,)
    distance = db.Column(db.Integer)


class XrefPersonFlight(db.Model):
    __tablename__ = "xref_person_flight"
    id = db.Column(db.Integer, primary_key=True)
    flight_id = sa.Column(db.Integer, sa.ForeignKey("flight.id"), index=True, nullable=False)
    person_id = sa.Column(db.Integer, sa.ForeignKey("person.id"), index=True, nullable=False)



