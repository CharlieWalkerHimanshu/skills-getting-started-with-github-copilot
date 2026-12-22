from src.app import activities

CHESS_CLUB = "Chess Club"
EXISTING_EMAIL = "michael@mergington.edu"
NEW_EMAIL = "newstudent@mergington.edu"


def test_get_activities_returns_all_activities(client):
    # Arrange: client fixture resets activities to baseline data

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    body = response.json()
    assert CHESS_CLUB in body
    assert body[CHESS_CLUB]["max_participants"] == 12


def test_signup_adds_new_participant(client):
    # Arrange
    assert NEW_EMAIL not in activities[CHESS_CLUB]["participants"]

    # Act
    response = client.post(f"/activities/{CHESS_CLUB}/signup", params={"email": NEW_EMAIL})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {NEW_EMAIL} for {CHESS_CLUB}"}
    assert NEW_EMAIL in activities[CHESS_CLUB]["participants"]


def test_signup_for_unknown_activity_returns_404(client):
    # Arrange
    unknown_activity = "Underwater Basket Weaving"

    # Act
    response = client.post(f"/activities/{unknown_activity}/signup", params={"email": NEW_EMAIL})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_twice_returns_400(client):
    # Arrange: EXISTING_EMAIL is already signed up for Chess Club

    # Act
    response = client.post(f"/activities/{CHESS_CLUB}/signup", params={"email": EXISTING_EMAIL})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student is already signed up"


def test_unregister_removes_participant(client):
    # Arrange: EXISTING_EMAIL is already signed up for Chess Club

    # Act
    response = client.post(f"/activities/{CHESS_CLUB}/unregister", params={"email": EXISTING_EMAIL})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {EXISTING_EMAIL} from {CHESS_CLUB}"}
    assert EXISTING_EMAIL not in activities[CHESS_CLUB]["participants"]


def test_unregister_unknown_activity_returns_404(client):
    # Arrange
    unknown_activity = "Underwater Basket Weaving"

    # Act
    response = client.post(f"/activities/{unknown_activity}/unregister", params={"email": EXISTING_EMAIL})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_not_signed_up_returns_400(client):
    # Arrange: NEW_EMAIL was never signed up for Chess Club

    # Act
    response = client.post(f"/activities/{CHESS_CLUB}/unregister", params={"email": NEW_EMAIL})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student is not signed up for this activity"
