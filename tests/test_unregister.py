"""
Tests for the unregister endpoint: DELETE /activities/{activity_name}/unregister
Follows the Arrange-Act-Assert (AAA) pattern.
"""


def test_unregister_signed_up_student_succeeds(client):
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"  # already seeded as a participant

    # Act
    response = client.delete(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from {activity_name}"


def test_unregister_removes_student_from_participants(client):
    # Arrange
    activity_name = "Chess Club"
    email = "daniel@mergington.edu"  # already seeded as a participant

    # Act
    client.delete(f"/activities/{activity_name}/unregister", params={"email": email})
    activities_response = client.get("/activities")

    # Assert
    participants = activities_response.json()[activity_name]["participants"]
    assert email not in participants


def test_unregister_unknown_activity_returns_404(client):
    # Arrange
    activity_name = "Nonexistent Club"
    email = "michael@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    assert response.status_code == 404


def test_unregister_student_not_signed_up_returns_400(client):
    # Arrange
    activity_name = "Chess Club"
    email = "not.registered@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student is not signed up for this activity"
