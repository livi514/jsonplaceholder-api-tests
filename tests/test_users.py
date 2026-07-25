import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# GET tests


def test_get_list_of_users():
    """Test that the full list of users is returned with the correct structure."""
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    users = response.json()
    assert len(users) == 10, f"Expected 10 users but got {len(users)}"

    for i, user in enumerate(users, start=1):
        assert user["id"] == i, f"Expected id == {i}, but got {user['id']}"
        assert isinstance(user["name"], str)
        assert isinstance(user["username"], str)
        assert isinstance(user["email"], str)
        assert isinstance(user["address"]["street"], str)
        assert isinstance(user["address"]["city"], str)
        assert isinstance(user["address"]["zipcode"], str)
        assert isinstance(user["phone"], str)
        assert isinstance(user["website"], str)
        assert isinstance(user["company"]["name"], str)


def test_get_user():
    """Test that a single user is returned with the correct field values."""
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    user = response.json()

    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"
    assert user["username"] == "Bret"
    assert user["email"] == "Sincere@april.biz"
    assert user["address"]["street"] == "Kulas Light"
    assert user["address"]["city"] == "Gwenborough"
    assert user["address"]["zipcode"] == "92998-3874"
    assert user["phone"] == "1-770-736-8031 x56442"
    assert user["website"] == "hildegard.org"
    assert user["company"]["name"] == "Romaguera-Crona"


def test_get_non_existent_user():
    """Negative test: requesting a user that doesn't exist should return 404."""
    response = requests.get(f"{BASE_URL}/users/999")
    assert response.status_code == 404, f"Expected 404 but got {response.status_code}"
    assert response.json() == {}


# POST tests


def test_create_user():
    """Test that a new user can be created."""
    url = f"{BASE_URL}/users"
    data = {
        "name": "John Doe",
        "username": "john123",
        "email": "johndoe123@somebusiness.com",
        "address": {
            "street": "Sample Street",
            "suite": "Apt. 1",
            "city": "Sample City",
            "zipcode": "123456",
            "geo": {"lat": "-12.3456", "lang": "78.9123"},
        },
        "phone": "12345678910",
        "website": "john.com",
        "company": {
            "name": "Some Business",
            "catchPhrase": "We do things",
            "bs": (
                "Nobody knows what we do but it is something"
            ),
        },
    }

    response = requests.post(url, json=data)
    assert response.status_code == 201, f"Expected 201 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    user = response.json()

    assert user["id"] == 11
    assert user["name"] == "John Doe"
    assert user["username"] == "john123"
    assert user["email"] == "johndoe123@somebusiness.com"
    assert user["address"]["street"] == "Sample Street"
    assert user["address"]["city"] == "Sample City"
    assert user["address"]["zipcode"] == "123456"
    assert user["phone"] == "12345678910"
    assert user["website"] == "john.com"
    assert user["company"]["name"] == "Some Business"


@pytest.mark.skip(
    reason=(
        "JSONPlaceholder does not validate input — missing fields return 201 "
        "instead of 400."
    )
)
def test_create_user_with_missing_fields():
    pass


@pytest.mark.skip(
    reason=(
        "JSONPlaceholder does not validate data types — incorrect types return "
        "201 instead of 400."
    )
)
def test_create_user_with_incorrect_data_types():
    pass


# PUT tests


def test_put_replaces_user():
    """Test that PUT replaces all fields of an existing user."""
    url = f"{BASE_URL}/users/1"
    data = {
        "name": "Jane Doe",
        "username": "jane123",
        "email": "janedoe123@somebusiness.com",
        "address": {
            "street": "Sample Street",
            "suite": "Apt. 1",
            "city": "Sample City",
            "zipcode": "123456",
            "geo": {"lat": "-12.3456", "lang": "78.9123"},
        },
        "phone": "10987654321",
        "website": "jane.com",
        "company": {
            "name": "Some Business",
            "catchPhrase": "We do things",
            "bs": (
                "Nobody knows what we do but it is something"
            ),
        },
    }

    response = requests.put(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    user = response.json()

    assert user["id"] == 1
    assert user["name"] == "Jane Doe"
    assert user["username"] == "jane123"
    assert user["email"] == "janedoe123@somebusiness.com"
    assert user["address"]["street"] == "Sample Street"
    assert user["address"]["city"] == "Sample City"
    assert user["address"]["zipcode"] == "123456"
    assert user["phone"] == "10987654321"
    assert user["website"] == "jane.com"
    assert user["company"]["name"] == "Some Business"


def test_put_non_existent_user():
    """Negative test: PUTting to a non-existent user returns 500."""
    url = f"{BASE_URL}/users/999"
    data = {
        "name": "Jane Doe",
        "username": "jane123",
        "email": "janedoe123@somebusiness.com",
        "address": {
            "street": "Sample Street",
            "suite": "Apt. 1",
            "city": "Sample City",
            "zipcode": "123456",
            "geo": {"lat": "-12.3456", "lang": "78.9123"},
        },
        "phone": "10987654321",
        "website": "jane.com",
        "company": {
            "name": "Some Business",
            "catchPhrase": "We do things",
            "bs": (
                "Nobody knows what we do but it is something"
            ),
        },
    }

    response = requests.put(url, json=data)
    assert response.status_code == 500, f"Expected 500 but got {response.status_code}"


# PATCH tests


def test_patching_user():
    """Test that PATCH updates only the specified fields."""
    url = f"{BASE_URL}/users/2"
    data = {"name": "Eva Howell", "email": "eva123@melissa.tv"}

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    user = response.json()

    assert user["id"] == 2
    assert user["name"] == "Eva Howell"
    assert user["username"] == "Antonette"
    assert user["email"] == "eva123@melissa.tv"
    assert user["address"]["street"] == "Victor Plains"
    assert user["address"]["city"] == "Wisokyburgh"
    assert user["address"]["zipcode"] == "90566-7771"
    assert user["phone"] == "010-692-6593 x09125"
    assert user["website"] == "anastasia.net"
    assert user["company"]["name"] == "Deckow-Crist"


# DELETE tests


def test_deleting_user():
    """Test that DELETE returns 200 and an empty body."""
    url = f"{BASE_URL}/users/3"
    response = requests.delete(url)

    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert response.json() == {}


def test_deleting_non_existent_user():
    """Negative test: deleting a non-existent user returns 200."""
    response = requests.delete(f"{BASE_URL}/users/999")

    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert response.json() == {}
