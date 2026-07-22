def test_get_activities(client):
    resp = client.get("/activities")
    assert resp.status_code == 200
    data = resp.json()
    assert "Chess Club" in data


def test_signup_and_remove_participant(client):
    activity = "Soccer Team"
    email = "tester@example.com"

    # ensure clean state
    resp = client.get("/activities")
    assert email not in resp.json()[activity]["participants"]

    # sign up
    resp = client.post(f"/activities/{activity}/signup", params={"email": email})
    assert resp.status_code == 200
    assert f"Signed up {email}" in resp.json()["message"]

    # verify added
    resp = client.get("/activities")
    assert email in resp.json()[activity]["participants"]

    # remove
    resp = client.delete(f"/activities/{activity}/participants/{email}")
    assert resp.status_code == 200
    assert f"Removed {email}" in resp.json()["message"]

    # verify removed
    resp = client.get("/activities")
    assert email not in resp.json()[activity]["participants"]
