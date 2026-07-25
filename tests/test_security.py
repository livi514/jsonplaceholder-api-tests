import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_api_uses_https():
    """Test that the API uses HTTPS rather than HTTP."""
    response = requests.get(f"{BASE_URL}/users")
    assert BASE_URL.startswith("https://"), "API should be served over HTTPS"
    assert response.status_code == 200


def test_security_headers():
    """
    Test the presence and values of security-related response headers.
    Document which expected headers are missing from JSONPlaceholder responses.
    """
    response = requests.get(f"{BASE_URL}/users")

    # X-Content-Type-Options should be 'nosniff' to prevent MIME type sniffing
    assert "nosniff" in response.headers.get("X-Content-Type-Options", "")

    # X-Frame-Options is not present. A real API should set DENY or SAMEORIGIN.
    assert response.headers.get("X-Frame-Options") is None

    # Strict-Transport-Security is not present. A real API should enforce HTTPS.
    assert response.headers.get("Strict-Transport-Security") is None

    # Content-Security-Policy is not present. A real API should restrict resources.
    assert response.headers.get("Content-Security-Policy") is None
