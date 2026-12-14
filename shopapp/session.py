"""Session handling and password hashing."""

import base64
import hashlib
import pickle


def load_session(cookie_value):
    raw = base64.b64decode(cookie_value)
    return pickle.loads(raw)


def hash_password(password):
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def cache_key(url):
    return hashlib.md5(url.encode("utf-8"), usedforsecurity=False).hexdigest()
