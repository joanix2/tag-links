"""Unit tests for security helpers (no database needed)."""
import pytest
from fastapi import HTTPException

from src.auth import INSECURE_SECRET_KEYS, secret_key_is_insecure

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("key", sorted(INSECURE_SECRET_KEYS))
def test_shipped_default_keys_are_flagged(key):
    assert secret_key_is_insecure(key)


def test_short_keys_are_flagged():
    assert secret_key_is_insecure("short-but-unique")


def test_a_long_random_key_is_accepted():
    assert not secret_key_is_insecure("q7VtZ0xN3m-Wd2bYhK9sLrE5uAcPf8Gj1oT4iXvQ6nM")


def test_reset_token_roundtrip_and_single_use():
    from src.auth import (
        create_password_reset_token,
        decode_access_token,
        password_fingerprint_matches,
        read_password_reset_token,
    )

    token = create_password_reset_token("u1", "hash-old")
    claims = read_password_reset_token(token)
    assert claims["user_id"] == "u1"
    assert password_fingerprint_matches(claims, "hash-old")
    assert not password_fingerprint_matches(claims, "hash-new")  # password changed: link is dead
    with pytest.raises(HTTPException):
        decode_access_token(token)  # cannot be used to log in


def test_garbage_and_login_tokens_are_not_reset_tokens():
    from src.auth import create_access_token, read_password_reset_token

    assert read_password_reset_token("nope") is None
    assert read_password_reset_token(create_access_token({"sub": "bob", "user_id": "u1"})) is None
