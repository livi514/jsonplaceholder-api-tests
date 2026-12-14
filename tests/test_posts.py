import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# GET tests


def test_get_list_of_posts():
    """Test that the full list of posts is returned with the correct structure."""
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    posts = response.json()
    assert len(posts) == 100, f"Expected 100 posts but got {len(posts)}"

    for i, post in enumerate(posts, start=1):
        assert post["id"] == i, f"Expected id == {i}, but got {post['id']}"
        assert isinstance(post["userId"], int) and post["userId"] in range(1, 11)
        assert isinstance(post["title"], str)
        assert isinstance(post["body"], str)


def test_get_post():
    """Test that a single post is returned with the correct field values."""
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert post["userId"] == 1
    assert post["id"] == 1

    expected_title = (
        "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    )
    assert post["title"] == expected_title

    expected_body = (
        "quia et suscipit\n"
        "suscipit recusandae consequuntur expedita et cum\n"
        "reprehenderit molestiae ut ut quas totam\n"
        "nostrum rerum est autem sunt rem eveniet architecto"
    )
    assert post["body"] == expected_body


def test_get_non_existent_post():
    """Negative test: requesting a post that doesn't exist should return 404."""
    response = requests.get(f"{BASE_URL}/posts/999")
    assert response.status_code == 404, f"Expected 404 but got {response.status_code}"
    assert response.json() == {}


def test_get_posts_by_user():
    """Test retrieving posts for a specific user via /users/{id}/posts."""
    response = requests.get(f"{BASE_URL}/users/1/posts")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    posts = response.json()
    assert len(posts) == 10, f"Expected 10 posts but got {len(posts)}"

    for post in posts:
        assert post["userId"] == 1, f"Expected userId == 1, but got {post['userId']}"
        assert isinstance(post["id"], int)
        assert isinstance(post["title"], str)
        assert isinstance(post["body"], str)


def test_get_posts_by_user_id():
    """Test retrieving posts via /posts?userId=1."""
    response = requests.get(f"{BASE_URL}/posts?userId=1")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    posts = response.json()
    assert len(posts) == 10, f"Expected 10 posts but got {len(posts)}"

    for post in posts:
        assert post["userId"] == 1, f"Expected userId == 1, but got {post['userId']}"
        assert isinstance(post["id"], int)
        assert isinstance(post["title"], str)
        assert isinstance(post["body"], str)


def test_get_posts_by_user_invalid_id():
    """Negative test: non-existent userId returns 200 with empty list."""
    response = requests.get(f"{BASE_URL}/posts?userId=999")
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert response.json() == [], "Expected empty list for non-existent userId"


# POST tests


def test_create_post():
    """Test that a new post can be created."""
    url = f"{BASE_URL}/posts"
    data = {"userId": 1, "title": "Example title", "body": "Example body"}

    response = requests.post(url, json=data)
    assert response.status_code == 201, f"Expected 201 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert post["id"] == 101
    assert post["userId"] == 1
    assert post["title"] == "Example title"
    assert post["body"] == "Example body"


@pytest.mark.skip(
    reason=(
        "JSONPlaceholder does not validate input — POSTing with missing fields "
        "returns 201 instead of 400."
    )
)
def test_create_post_with_missing_fields():
    pass


@pytest.mark.skip(
    reason=(
        "JSONPlaceholder does not validate data types — POSTing incorrect types "
        "returns 201 instead of 400."
    )
)
def test_create_post_with_incorrect_data_types():
    pass


def test_create_post_by_user():
    """Test creating a post via /users/{id}/posts."""
    url = f"{BASE_URL}/users/1/posts"
    data = {"title": "User 1's post", "body": "New post by user 1"}

    response = requests.post(url, json=data)
    assert response.status_code == 201, f"Expected 201 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert post["id"] == 101
    assert int(post["userId"]) == 1
    assert post["title"] == "User 1's post"
    assert post["body"] == "New post by user 1"


def test_create_post_by_non_existent_user():
    """Negative test: creating a post via /users/{id}/posts where user doesn't exist."""
    url = f"{BASE_URL}/users/999/posts"
    data = {"title": "User 999's post", "body": "New post by user 999"}

    response = requests.post(url, json=data)
    assert response.status_code == 201, f"Expected 201 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert post["id"] == 101
    assert int(post["userId"]) == 999
    assert post["title"] == "User 999's post"
    assert post["body"] == "New post by user 999"


# PUT tests


def test_put_replaces_post():
    """Test that PUT replaces all fields of an existing post."""
    url = f"{BASE_URL}/posts/1"
    data = {"userId": 1, "title": "New title", "body": "New body"}

    response = requests.put(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 1
    assert post["title"] == "New title"
    assert post["body"] == "New body"


def test_put_non_existent_post():
    """Negative test: PUT to non-existent post returns 404."""
    url = f"{BASE_URL}/posts/999"
    data = {"userId": 1, "title": "New title", "body": "New body"}

    response = requests.put(url, json=data)
    assert response.status_code == 404, f"Expected 404 but got {response.status_code}"


def test_put_with_other_users_id():
    """Test PUTting a post with a different userId."""
    url = f"{BASE_URL}/posts/1"
    data = {"userId": 2, "title": "New title", "body": "New body"}

    response = requests.put(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 2
    assert post["id"] == 1
    assert post["title"] == "New title"
    assert post["body"] == "New body"


def test_put_with_invalid_user_id():
    """Test PUTting a post with a userId that doesn't exist."""
    url = f"{BASE_URL}/posts/1"
    data = {"userId": 999, "title": "New title", "body": "New body"}

    response = requests.put(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 999
    assert post["id"] == 1
    assert post["title"] == "New title"
    assert post["body"] == "New body"


# PATCH tests


def test_patching_post_title():
    """Test that PATCH updates only the title field."""
    url = f"{BASE_URL}/posts/2"
    data = {"title": "New title"}

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 2
    assert post["title"] == "New title"

    expected_body = (
        "est rerum tempore vitae\n"
        "sequi sint nihil reprehenderit dolor beatae ea dolores neque\n"
        "fugiat blanditiis voluptate porro vel nihil molestiae ut reiciendis\n"
        "qui aperiam non debitis possimus qui neque nisi nulla"
    )
    assert post["body"] == expected_body


def test_patching_post_body():
    """Test that PATCH updates only the body field."""
    url = f"{BASE_URL}/posts/3"
    data = {"body": "New body"}

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 3

    expected_title = "ea molestias quasi exercitationem repellat qui ipsa sit aut"
    assert post["title"] == expected_title
    assert post["body"] == "New body"


def test_patching_post_id_to_existing_post_id():
    """Test PATCHing a post's id to an existing id."""
    url = f"{BASE_URL}/posts/4"
    data = {"id": 5}

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 5
    assert post["title"] == "eum et est occaecati"

    expected_body = (
        "ullam et saepe reiciendis voluptatem adipisci\n"
        "sit amet autem assumenda provident rerum culpa\n"
        "quis hic commodi nesciunt rem tenetur doloremque ipsam iure\n"
        "quis sunt voluptatem rerum illo velit"
    )
    assert post["body"] == expected_body


def test_patching_post_id_to_nonexistent_post_id():
    """Test PATCHing a post's id to a non-existent id."""
    url = f"{BASE_URL}/posts/4"
    data = {"id": 999}

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 999
    assert post["title"] == "eum et est occaecati"

    expected_body = (
        "ullam et saepe reiciendis voluptatem adipisci\n"
        "sit amet autem assumenda provident rerum culpa\n"
        "quis hic commodi nesciunt rem tenetur doloremque ipsam iure\n"
        "quis sunt voluptatem rerum illo velit"
    )
    assert post["body"] == expected_body


def test_patching_user_id_to_existing_user_id():
    """Test PATCHing a post's userId with incorrect field name."""
    url = f"{BASE_URL}/posts/5"
    data = {"userID": 2}  # incorrect field name

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 5
    assert post["title"] == "nesciunt quas odio"

    expected_body = (
        "repudiandae veniam quaerat sunt sed\n"
        "alias aut fugiat sit autem sed est\n"
        "voluptatem omnis possimus esse voluptatibus quis\n"
        "est aut tenetur dolor neque"
    )
    assert post["body"] == expected_body


def test_patching_user_id_to_nonexistent_user_id():
    """Test PATCHing userId to non-existent userId with incorrect field name."""
    url = f"{BASE_URL}/posts/5"
    data = {"userID": 999}  # incorrect field name

    response = requests.patch(url, json=data)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()

    assert int(post["userId"]) == 1
    assert post["id"] == 5
    assert post["title"] == "nesciunt quas odio"

    expected_body = (
        "repudiandae veniam quaerat sunt sed\n"
        "alias aut fugiat sit autem sed est\n"
        "voluptatem omnis possimus esse voluptatibus quis\n"
        "est aut tenetur dolor neque"
    )
    assert post["body"] == expected_body


# DELETE tests


def test_deleting_post():
    """Test that DELETE returns 200 and an empty body."""
    url = f"{BASE_URL}/posts/4"
    response = requests.delete(url)

    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert response.json() == {}


def test_delete_non_existent_post():
    """Negative test: deleting a non-existent post returns 200."""
    response = requests.delete(f"{BASE_URL}/posts/999")

    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    assert response.json() == {}
