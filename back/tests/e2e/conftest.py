"""Fixtures for end-to-end journeys: real FastAPI app, real Neo4j, real JWT."""
import pytest

PASSWORD = "s3cret-pass"


class Session:
    """A registered and logged-in user talking to the API."""

    def __init__(self, client, username):
        self.client = client
        self.username = username
        client.post(
            "/api/auth/register",
            json={"username": username, "password": PASSWORD, "email": f"{username}@example.com"},
        ).raise_for_status()
        login = client.post("/api/auth/token", data={"username": username, "password": PASSWORD})
        login.raise_for_status()
        self.headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
        # Same calls as the front-end makes right after login (AuthContext): register creates the document-type
        # tags without the system flag, and the migration marks them (ticket 007-11).
        self.post("/tags/initialize-system-tags").raise_for_status()
        self.post("/tags/migrate-system-tags").raise_for_status()

    def request(self, method, path, **kwargs):
        return self.client.request(method, f"/api{path}", headers=self.headers, **kwargs)

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def put(self, path, **kwargs):
        return self.request("PUT", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)

    def make_tag(self, name, color="#123456"):
        response = self.post("/tags/", json={"name": name, "color": color})
        assert response.status_code == 201, response.text
        return response.json()

    def make_url(self, url, title=None, tag_ids=()):
        response = self.post("/urls/", json={"url": url, "title": title, "tag_ids": list(tag_ids)})
        assert response.status_code == 201, response.text
        return response.json()


@pytest.fixture
def alice(client):
    return Session(client, "alice")


@pytest.fixture
def bob(client):
    return Session(client, "bob")
