"""Repository-level tests against a real Neo4j (cleaned around each test by conftest)."""
import pytest

from src.models.tag import TagCreate
from src.models.url import URLCreate
from src.models.user import UserCreate
from src.repositories.tag_repository import TagRepository
from src.repositories.url_repository import URLRepository
from src.repositories.user_repository import UserRepository

pytestmark = pytest.mark.integration


@pytest.fixture
def repos(test_db):
    return UserRepository(test_db), TagRepository(test_db), URLRepository(test_db)


@pytest.fixture
def user(repos):
    users, _, _ = repos
    return users.create(UserCreate(username="repo-user", password="s3cret-pass"))


def make_url(urls, user, title, tag_ids=()):
    return urls.create(URLCreate(url=f"https://{title}.test", title=title, user_id=user.id, tag_ids=list(tag_ids)))


def test_creating_a_tag_with_an_existing_name_returns_the_existing_tag(repos, user):
    _, tags, _ = repos
    first = tags.create(TagCreate(name="python", user_id=user.id))
    again = tags.create(TagCreate(name="python", color="#ffffff", user_id=user.id))
    assert again.id == first.id
    assert len(tags.get_all_by_user(user.id)) == 1


def test_tags_are_listed_alphabetically_ignoring_case(repos, user):
    _, tags, _ = repos
    for name in ("banana", "Cherry", "apple", "Avocado"):
        tags.create(TagCreate(name=name, user_id=user.id))
    assert [t.name for t in tags.get_all_by_user(user.id)] == ["apple", "Avocado", "banana", "Cherry"]


def test_non_system_listing_hides_system_tags(repos, user):
    _, tags, _ = repos
    tags.create(TagCreate(name="Favoris", user_id=user.id, is_system=True))
    tags.create(TagCreate(name="mine", user_id=user.id))
    assert [t.name for t in tags.get_all_by_user_non_system(user.id)] == ["mine"]


def test_filter_by_tags_or_and_and(repos, user):
    _, tags, urls = repos
    a = tags.create(TagCreate(name="a", user_id=user.id))
    b = tags.create(TagCreate(name="b", user_id=user.id))
    make_url(urls, user, "only-a", [a.id])
    make_url(urls, user, "both", [a.id, b.id])
    make_url(urls, user, "none")

    either, _ = urls.filter_by_tags(user_id=user.id, tag_ids=[a.id, b.id], match_mode="OR")
    both, _ = urls.filter_by_tags(user_id=user.id, tag_ids=[a.id, b.id], match_mode="AND")
    assert sorted(u.title for u in either) == ["both", "only-a"]
    assert [u.title for u in both] == ["both"]


def test_lookup_by_tag_names_supports_any_and_all(repos, user):
    _, tags, urls = repos
    a = tags.create(TagCreate(name="a", user_id=user.id))
    b = tags.create(TagCreate(name="b", user_id=user.id))
    make_url(urls, user, "only-a", [a.id])
    make_url(urls, user, "both", [a.id, b.id])

    assert sorted(u.title for u in urls.get_by_user_and_any_tag_name(user.id, ["a", "b"])) == ["both", "only-a"]
    assert [u.title for u in urls.get_by_user_and_tag_names(user.id, ["a", "b"])] == ["both"]


def test_merge_moves_every_link_to_the_target_tag(repos, user):
    _, tags, urls = repos
    x = tags.create(TagCreate(name="x", user_id=user.id))
    y = tags.create(TagCreate(name="y", user_id=user.id))
    make_url(urls, user, "one", [x.id])
    make_url(urls, user, "two", [x.id, y.id])

    result = tags.merge_tags([x.id, y.id], x.id, "xy", "#abcdef")
    assert result["urls_updated"] >= 1
    remaining = tags.get_all_by_user(user.id)
    assert [t.name for t in remaining] == ["xy"]
    linked, _ = urls.filter_by_tags(user_id=user.id, tag_ids=[x.id], match_mode="OR")
    assert sorted(u.title for u in linked) == ["one", "two"]
