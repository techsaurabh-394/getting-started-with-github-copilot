"""
Tests for the /activities endpoint.
Follows the Arrange-Act-Assert (AAA) pattern.
"""


def test_get_activities_returns_200(client):
    # Arrange
    # (no extra setup needed; app starts with sample activities)

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200


def test_get_activities_returns_known_activity(client):
    # Arrange
    expected_activity = "Chess Club"

    # Act
    response = client.get("/activities")
    data = response.json()

    # Assert
    assert expected_activity in data
    assert "description" in data[expected_activity]
    assert "participants" in data[expected_activity]


def test_get_activities_returns_all_seeded_activities(client):
    # Arrange
    expected_minimum_count = 4

    # Act
    response = client.get("/activities")
    data = response.json()

    # Assert
    assert len(data) >= expected_minimum_count
