"""End-to-end journeys through the public HTTP API, from sign-up to account deletion."""
import pytest

from tests.e2e.conftest import PASSWORD

pytestmark = pytest.mark.e2e


def titles(page):
    return sorted(item["title"] for item in page["items"])


class TestAuthentication:
    def test_register_login_and_read_profile(self, client, alice):
        me = alice.get("/auth/me")
        assert me.status_code == 200
        assert me.json()["username"] == "alice"
        assert me.json()["tag_match_mode"] == "OR"

    def test_duplicate_username_is_rejected(self, client, alice):
        response = client.post("/api/auth/register", json={"username": "alice", "password": PASSWORD})
        assert response.status_code == 400

    def test_wrong_password_is_rejected(self, client, alice):
        response = client.post("/api/auth/token", data={"username": "alice", "password": "wrong-password"})
        assert response.status_code == 401

    @pytest.mark.parametrize("path", ["/api/tags/", "/api/urls/", "/api/auth/me", "/api/api-tokens/"])
    def test_protected_routes_need_a_token(self, client, path):
        assert client.get(path).status_code == 401


class TestTags:
    def test_tag_lifecycle(self, alice):
        tag = alice.make_tag("python")
        assert alice.get(f"/tags/{tag['id']}").json()["name"] == "python"

        updated = alice.put(f"/tags/{tag['id']}", json={"name": "python3"})
        assert updated.status_code == 200
        assert updated.json()["name"] == "python3"

        assert alice.delete(f"/tags/{tag['id']}").status_code == 204
        assert alice.get(f"/tags/{tag['id']}").status_code == 404

    def test_system_tags_are_hidden_and_immutable(self, alice):
        alice.make_tag("visible")
        default = alice.get("/tags/", params={"limit": 100}).json()
        assert [t["name"] for t in default["items"]] == ["visible"]

        with_system = alice.get("/tags/", params={"include_system": True, "limit": 100}).json()
        system = [t for t in with_system["items"] if t["is_system"]]
        assert {"Favoris", "Partage", "PDF"} <= {t["name"] for t in system}

        assert alice.put(f"/tags/{system[0]['id']}", json={"name": "renamed"}).status_code == 403
        assert alice.delete(f"/tags/{system[0]['id']}").status_code == 403

    def test_document_type_tags_are_system_tags_from_registration(self, alice):
        everything = alice.get("/tags/", params={"include_system": True, "limit": 100}).json()["items"]
        types = [t for t in everything if t["color"] == "#92400E"]
        assert {"PDF", "Application", "Autre"} <= {t["name"] for t in types}
        assert all(t["is_system"] for t in types)

    def test_creating_a_tag_twice_returns_the_same_tag(self, alice):
        first = alice.make_tag("same-name")
        second = alice.post("/tags/", json={"name": "same-name", "color": "#ffffff"})
        assert second.json()["id"] == first["id"]
        names = [t["name"] for t in alice.get("/tags/", params={"limit": 100}).json()["items"]]
        assert names.count("same-name") == 1

    def test_search_is_fuzzy(self, alice):
        alice.make_tag("python")
        alice.make_tag("cooking")
        found = alice.get("/tags/search/", params={"q": "pyhton", "threshold": 0.5})
        assert found.status_code == 200
        assert [t["name"] for t in found.json()] == ["python"]

    def test_tags_are_private_to_their_owner(self, alice, bob):
        alice.make_tag("secret-topic")
        assert bob.get("/tags/", params={"limit": 100}).json()["items"] == []


class TestTagRelations:
    def test_parent_composed_and_related_relations(self, alice):
        parent, child, part, other = (alice.make_tag(n) for n in ("parent", "child", "part", "other"))
        assert alice.post(f"/tags/{parent['id']}/parent-of/{child['id']}").status_code == 201
        assert alice.post(f"/tags/{parent['id']}/composed-of/{part['id']}").status_code == 201
        assert alice.post(f"/tags/{parent['id']}/related-to/{other['id']}").status_code == 201

        relations = alice.get(f"/tags/{parent['id']}/relations").json()
        assert [t["id"] for t in relations["children"]] == [child["id"]]
        assert [t["id"] for t in relations["composed_of"]] == [part["id"]]
        assert [t["id"] for t in relations["related_to"]] == [other["id"]]
        assert alice.get(f"/tags/{child['id']}/relations").json()["parents"][0]["id"] == parent["id"]

    def test_a_tag_cannot_be_related_to_itself(self, alice):
        tag = alice.make_tag("loop")
        assert alice.post(f"/tags/{tag['id']}/parent-of/{tag['id']}").status_code == 400

    def test_relation_can_be_deleted(self, alice):
        parent, child = alice.make_tag("p"), alice.make_tag("c")
        alice.post(f"/tags/{parent['id']}/parent-of/{child['id']}")
        assert alice.delete(f"/tags/{parent['id']}/PARENT_OF/{child['id']}").status_code == 204
        assert alice.get(f"/tags/{parent['id']}/relations").json()["children"] == []


class TestLinks:
    def test_link_lifecycle_with_tags(self, alice):
        news = alice.make_tag("news")
        link = alice.make_url("https://example.com/a", "Example A", [news["id"]])
        assert [t["name"] for t in link["tags"]] == ["news"]

        updated = alice.put(f"/urls/{link['id']}", json={"title": "Renamed"})
        assert updated.status_code == 200
        assert updated.json()["title"] == "Renamed"

        assert alice.delete(f"/urls/{link['id']}").status_code == 204
        assert alice.get("/urls/").json()["total"] == 0

    def test_tag_filter_or_and_untagged(self, alice):
        a, b = alice.make_tag("a"), alice.make_tag("b")
        alice.make_url("https://one.test", "one", [a["id"]])
        alice.make_url("https://two.test", "two", [a["id"], b["id"]])
        alice.make_url("https://three.test", "three")
        both = f"{a['id']},{b['id']}"

        assert titles(alice.get("/urls/", params={"tag_ids": a["id"]}).json()) == ["one", "two"]
        assert titles(alice.get("/urls/", params={"tag_ids": both, "match_mode": "OR"}).json()) == ["one", "two"]
        assert titles(alice.get("/urls/", params={"tag_ids": both, "match_mode": "AND"}).json()) == ["two"]
        assert titles(alice.get("/urls/", params={"show_untagged": True}).json()) == ["three"]

    def test_pagination(self, alice):
        for i in range(5):
            alice.make_url(f"https://page{i}.test", f"page {i}")
        first = alice.get("/urls/", params={"skip": 0, "limit": 2}).json()
        assert (first["total"], len(first["items"]), first["has_more"]) == (5, 2, True)
        last = alice.get("/urls/", params={"skip": 4, "limit": 2}).json()
        assert (len(last["items"]), last["has_more"]) == (1, False)

    def test_fuzzy_search_prefers_the_title(self, alice):
        alice.make_url("https://docs.test/fastapi", "FastAPI documentation")
        alice.make_url("https://cook.test", "Pasta recipes")
        found = alice.get("/urls/search/", params={"q": "fastapi"})
        assert found.status_code == 200
        assert found.json()[0]["title"] == "FastAPI documentation"

    def test_bulk_delete_only_removes_own_links(self, alice, bob):
        mine = alice.make_url("https://mine.test", "mine")
        theirs = bob.make_url("https://theirs.test", "theirs")
        result = alice.post("/urls/bulk-delete", json={"url_ids": [mine["id"], theirs["id"]]}).json()
        assert result["deleted"] == 1
        assert len(result["errors"]) == 1
        assert bob.get("/urls/").json()["total"] == 1

    def test_csv_bulk_import_merges_duplicates(self, alice):
        row = {"url": "https://csv.test", "title": "csv", "tags": ["import"]}
        first = alice.post("/urls/bulk-import", json={"links": [row]})
        assert first.json()["success"] == 1, first.text
        second = alice.post("/urls/bulk-import", json={"links": [{**row, "tags": ["extra"]}]})
        assert second.json()["success"] == 1, second.text
        page = alice.get("/urls/").json()
        assert page["total"] == 1
        assert {t["name"] for t in page["items"][0]["tags"]} == {"import", "extra"}


class TestMergeTags:
    def test_merge_moves_links_without_duplicating_them(self, alice):
        x, y = alice.make_tag("x"), alice.make_tag("y")
        alice.make_url("https://only-x.test", "only x", [x["id"]])
        alice.make_url("https://both.test", "both", [x["id"], y["id"]])

        merged = alice.post(
            "/tags/merge",
            json={"source_tag_ids": [x["id"], y["id"]], "target_tag_id": {"name": "xy", "color": "#abcdef"}},
        )
        assert merged.status_code == 200, merged.text

        tags = alice.get("/tags/", params={"limit": 100}).json()["items"]
        assert [t["name"] for t in tags] == ["xy"]
        page = alice.get("/urls/", params={"tag_ids": tags[0]["id"]}).json()
        assert titles(page) == ["both", "only x"]
        assert all(len(item["tags"]) == 1 for item in page["items"])

    def test_merge_needs_two_tags(self, alice):
        x = alice.make_tag("solo")
        response = alice.post(
            "/tags/merge",
            json={"source_tag_ids": [x["id"]], "target_tag_id": {"name": "n", "color": "#000000"}},
        )
        assert response.status_code == 400


class TestPublicApiToken:
    def test_token_gives_read_access_to_links(self, client, alice):
        tag = alice.make_tag("shared-tag")
        alice.make_url("https://public.test", "public", [tag["id"]])
        alice.make_url("https://private.test", "private")

        created = alice.post("/api-tokens/", json={"name": "ci"})
        assert created.status_code == 201
        bearer = {"Authorization": f"Bearer {created.json()['token']}"}

        everything = client.get("/api/public/links", headers=bearer)
        assert everything.status_code == 200
        assert sorted(item["title"] for item in everything.json()) == ["private", "public"]
        filtered = client.get("/api/public/links", headers=bearer, params={"tags": "shared-tag"})
        assert [item["title"] for item in filtered.json()] == ["public"]

        either = client.get("/api/public/links", headers=bearer, params={"tags": "shared-tag,missing", "match": "OR"})
        assert [item["title"] for item in either.json()] == ["public"]
        both = client.get("/api/public/links", headers=bearer, params={"tags": "shared-tag,missing", "match": "AND"})
        assert both.json() == []

        listed = alice.get("/api-tokens/").json()
        assert len(listed) == 1
        assert listed[0]["token"] != created.json()["token"]  # only shown once, never listed in clear

        assert alice.delete(f"/api-tokens/{created.json()['id']}").status_code == 204
        assert client.get("/api/public/links", headers=bearer).status_code == 401

    def test_missing_or_bad_token_is_rejected(self, client):
        assert client.get("/api/public/links").status_code == 401
        assert client.get("/api/public/links", headers={"Authorization": "Bearer nope"}).status_code == 401


class TestAccountDeletion:
    def test_deleting_the_account_removes_the_data_and_the_login(self, client, alice, bob):
        alice.make_tag("gone")
        alice.make_url("https://gone.test", "gone")
        bob.make_url("https://kept.test", "kept")

        assert alice.delete("/auth/me").status_code == 204

        login = client.post("/api/auth/token", data={"username": "alice", "password": PASSWORD})
        assert login.status_code == 401
        assert bob.get("/urls/").json()["total"] == 1


class TestPasswordReset:
    def test_forgot_password_answers_the_same_for_unknown_addresses(self, client, alice):
        known = client.post("/api/auth/forgot-password", json={"email": "alice@example.com"})
        unknown = client.post("/api/auth/forgot-password", json={"email": "nobody@example.com"})
        assert known.status_code == unknown.status_code == 202
        assert known.json() == unknown.json()

    def test_a_forged_reset_token_is_refused(self, client, alice):
        response = client.post("/api/auth/reset-password", json={"token": "forged", "password": "another-pass"})
        assert response.status_code == 400
        # the original password still works
        assert client.post("/api/auth/token", data={"username": "alice", "password": PASSWORD}).status_code == 200

    def test_changing_the_password_stores_a_hash_that_login_accepts(self, client, alice):
        me = alice.get("/auth/me").json()
        assert alice.put(f"/users/{me['id']}", json={"password": "changed-pass-1"}).status_code == 200
        assert client.post("/api/auth/token", data={"username": "alice", "password": PASSWORD}).status_code == 401
        relogin = client.post("/api/auth/token", data={"username": "alice", "password": "changed-pass-1"})
        assert relogin.status_code == 200


class TestAccessControl:
    """Every route needs a token, and a resource is only reachable by its owner."""

    @pytest.mark.parametrize(
        "method,path",
        [
            ("GET", "/api/users/"),
            ("GET", "/api/users/{user}"),
            ("PUT", "/api/users/{user}"),
            ("DELETE", "/api/users/{user}"),
            ("GET", "/api/users/{user}/content"),
            ("POST", "/api/users/{user}/profile-picture"),
            ("DELETE", "/api/users/{user}/profile-picture"),
            ("GET", "/api/urls/{url}"),
            ("GET", "/api/urls/{url}/tags"),
            ("PUT", "/api/urls/{url}"),
            ("DELETE", "/api/urls/{url}"),
            ("POST", "/api/urls/{url}/tags/{tag}"),
            ("DELETE", "/api/urls/{url}/tags/{tag}"),
            ("GET", "/api/urls/by-user/{user}"),
            ("GET", "/api/urls/by-tag/{tag}"),
            ("GET", "/api/tags/{tag}"),
            ("GET", "/api/tags/{tag}/relations"),
            ("PUT", "/api/tags/{tag}"),
            ("DELETE", "/api/tags/{tag}"),
            ("POST", "/api/tags/{tag}/parent-of/{tag}"),
            ("DELETE", "/api/tags/{tag}/PARENT_OF/{tag}"),
            ("GET", "/api/files/"),
            ("POST", "/api/files/"),
            ("GET", "/api/files/{file}"),
            ("DELETE", "/api/files/{file}"),
        ],
    )
    def test_anonymous_requests_are_rejected(self, client, alice, method, path):
        ids = {
            "user": alice.get("/auth/me").json()["id"],
            "url": alice.make_url("https://alice-only.test", "alice only")["id"],
            "tag": alice.make_tag("alice-tag")["id"],
            "file": alice.post("/files/", json={"filename": "a.txt", "file_path": "/a.txt"}).json()["id"],
        }
        response = client.request(method, path.format(**ids))
        assert response.status_code == 401

    def test_another_user_cannot_touch_a_link(self, alice, bob):
        link = alice.make_url("https://alice-only.test", "alice only")
        tag = bob.make_tag("bobs")
        assert bob.get(f"/urls/{link['id']}").status_code == 404
        assert bob.get(f"/urls/{link['id']}/tags").status_code == 404
        assert bob.put(f"/urls/{link['id']}", json={"title": "hacked"}).status_code == 404
        assert bob.delete(f"/urls/{link['id']}").status_code == 404
        assert bob.post(f"/urls/{link['id']}/tags/{tag['id']}").status_code == 404
        assert alice.get(f"/urls/{link['id']}").json()["title"] == "alice only"

    def test_another_user_cannot_touch_a_tag(self, alice, bob):
        tag = alice.make_tag("alice-tag")
        own = bob.make_tag("bobs")
        assert bob.get(f"/tags/{tag['id']}").status_code == 404
        assert bob.get(f"/tags/{tag['id']}/relations").status_code == 404
        assert bob.put(f"/tags/{tag['id']}", json={"name": "hacked"}).status_code == 404
        assert bob.delete(f"/tags/{tag['id']}").status_code == 404
        assert bob.post(f"/tags/{own['id']}/parent-of/{tag['id']}").status_code == 404
        assert alice.get(f"/tags/{tag['id']}").json()["name"] == "alice-tag"

    def test_a_link_cannot_carry_another_users_tag(self, alice, bob):
        tag = alice.make_tag("alice-tag")
        response = bob.post("/urls/", json={"url": "https://bob.test", "tag_ids": [tag["id"]]})
        assert response.status_code == 404
        assert bob.get("/urls/").json()["total"] == 0

    def test_another_user_cannot_read_or_delete_an_account(self, alice, bob):
        alice_id = alice.get("/auth/me").json()["id"]
        assert bob.get(f"/users/{alice_id}").status_code == 403
        assert bob.put(f"/users/{alice_id}", json={"full_name": "hacked"}).status_code == 403
        assert bob.delete(f"/users/{alice_id}").status_code == 403
        assert [u["username"] for u in bob.get("/users/").json()] == ["bob"]
        assert alice.get("/auth/me").status_code == 200

    def test_files_belong_to_their_owner(self, alice, bob):
        created = alice.post("/files/", json={"filename": "a.txt", "file_path": "/a.txt"})
        assert created.status_code == 201, created.text
        file_id = created.json()["id"]
        assert [f["id"] for f in alice.get("/files/").json()] == [file_id]
        assert bob.get("/files/").json() == []
        assert bob.get(f"/files/{file_id}").status_code == 404
        assert bob.delete(f"/files/{file_id}").status_code == 404
        assert bob.get(f"/files/by-user/{alice.get('/auth/me').json()['id']}").status_code == 403
