from lib.counter import Counter


def test_counter_returns_user_count():
    counter = Counter()
    counter.add(3)
    counter.add(3)
    result = counter.report()
    assert result == f"Counted to 6 so far."

    