import pytest
from app.utils import generate_short_id

def test_generate_short_id_length():
    short_id = generate_short_id(8)
    assert len(short_id) == 8

def test_generate_chort_id_contains_allowed_chars():
    short_id = generate_short_id()
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
    assert all(ch in allowed for ch in short_id)