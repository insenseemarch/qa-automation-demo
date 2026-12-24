import pytest

pytestmark = pytest.mark.api


def test_get_created_booking(api, booking):
    booking_id, payload = booking
    response = api.get(f"/booking/{booking_id}")
    assert response.status == 200
    assert response.json() == payload


def test_bad_credentials_return_no_token(api):
    response = api.post("/auth", data={"username": "admin", "password": "wrong"})
    body = response.json()
    assert "token" not in body
    assert body["reason"] == "Bad credentials"


def test_delete_without_token_is_forbidden(api, booking):
    booking_id, _ = booking
    assert api.delete(f"/booking/{booking_id}").status == 403
    assert api.get(f"/booking/{booking_id}").status == 200


def test_delete_with_token(api, token, booking):
    booking_id, _ = booking
    response = api.delete(f"/booking/{booking_id}", headers={"Cookie": f"token={token}"})
    assert response.status == 201
    assert api.get(f"/booking/{booking_id}").status == 404
