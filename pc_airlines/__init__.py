from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
db = SQLAlchemy(app)

from pc_airlines import models

with app.app_context():
    db.create_all()
    from pc_airlines.data import load_data
    load_data()
    from pc_airlines.routes import *
