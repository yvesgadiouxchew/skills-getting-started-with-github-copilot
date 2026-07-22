from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_student_cannot_register_twice_for_same_activity():
    activity_name = "Chess Club"
    email = "new.student@mergington.edu"

    first_response = client.post(
        f"/activities/{activity_name}/signup?email={email}"
    )
    assert first_response.status_code == 200

    second_response = client.post(
        f"/activities/{activity_name}/signup?email={email}"
    )

    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Student is already signed up"


def test_student_can_be_removed_from_activity():
    activity_name = "Chess Club"
    email = "remove.student@mergington.edu"

    signup_response = client.post(
        f"/activities/{activity_name}/signup?email={email}"
    )
    assert signup_response.status_code == 200

    delete_response = client.delete(
        f"/activities/{activity_name}/participants/{email}"
    )

    assert delete_response.status_code == 200

    activities_response = client.get("/activities")
    assert email not in activities_response.json()[activity_name]["participants"]
