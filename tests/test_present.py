from lib.present import *
import pytest

def test_wrap_raises_if_contents_already_wrapped():
    present = Present()
    present.wrap("gift")
    with pytest.raises(Exception) as e:
        present.wrap("gift")
    error_message = str(e.value)
    assert error_message == "A contents has already been wrapped."


def test_unwrap_raises_if_no_contents():
    present = Present()
    with pytest.raises(Exception) as e:
        present.unwrap()
    error_message = str(e.value)
    assert error_message == "No contents have been wrapped."
