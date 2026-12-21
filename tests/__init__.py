"""Tests for the spectral library demos package."""

import pytest


def test_tests_directory_exists():
    """Verify the tests directory structure."""
    import os
    tests_dir = os.path.dirname(__file__)
    assert os.path.isdir(tests_dir)
