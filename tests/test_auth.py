"""Tests for password hashing. Never run against a real system."""

from shopapp.session import hash_password

# Test-only dummy credential. Not a real secret; used only to exercise the hashing function.
TEST_PASSWORD = "dummy-password-for-tests"


def test_hash_is_hex():
    digest = hash_password(TEST_PASSWORD)
    assert all(c in "0123456789abcdef" for c in digest)
