import pytest

from pc_airlines import app
from pc_airlines import data

from .fixtures import flight_fixture, person_fixture


@pytest.fixture(autouse=True, scope="function")
def clean_database():
    with app.app_context():
        data.clean_database()
        yield


@pytest.fixture(name="client")
def client_fixture():
    return app.test_client()
