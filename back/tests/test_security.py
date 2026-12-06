"""Unit tests for security helpers (no database needed)."""
import pytest

from src.auth import INSECURE_SECRET_KEYS, secret_key_is_insecure

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("key", sorted(INSECURE_SECRET_KEYS))
def test_shipped_default_keys_are_flagged(key):
    assert secret_key_is_insecure(key)


def test_short_keys_are_flagged():
    assert secret_key_is_insecure("short-but-unique")


def test_a_long_random_key_is_accepted():
    assert not secret_key_is_insecure("q7VtZ0xN3m-Wd2bYhK9sLrE5uAcPf8Gj1oT4iXvQ6nM")
