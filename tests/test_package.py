"""Tests for the package-level API in dev_url_slugify/__init__.py."""

import re

import dev_url_slugify
from dev_url_slugify import __version__, greet


def test_greet_defaults_to_world():
    assert greet() == "hello, world"


def test_greet_uses_given_name():
    assert greet("factory") == "hello, factory"


def test_greet_accepts_keyword_argument():
    assert greet(name="factory") == "hello, factory"


def test_greet_empty_name_is_not_an_error():
    assert greet("") == "hello, "


def test_greet_preserves_unicode():
    assert greet("Zoë") == "hello, Zoë"


def test_version_looks_like_a_release_version():
    assert re.match(r"^\d+\.\d+", __version__)


def test_all_exports_the_public_api():
    assert set(dev_url_slugify.__all__) == {"__version__", "greet"}
