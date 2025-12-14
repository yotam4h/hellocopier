"""Test HelloCopier."""

import hellocopier


def test_import() -> None:
    """Test that the app can be imported."""
    assert isinstance(hellocopier.__name__, str)
