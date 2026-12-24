import pytest

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(
        base_url=BASE_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def token(api):
    response = api.post("/auth", data={"username": "admin", "password": "password123"})
    assert response.ok
    return response.json()["token"]


@pytest.fixture
def booking(api, token):
    payload = {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }
    response = api.post("/booking", data=payload)
    assert response.ok
    booking_id = response.json()["bookingid"]
    yield booking_id, payload
    api.delete(f"/booking/{booking_id}", headers={"Cookie": f"token={token}"})
