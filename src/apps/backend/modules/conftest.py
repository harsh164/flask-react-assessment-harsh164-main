import pytest
from server import app   # server.py is inside src/apps/backend


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
