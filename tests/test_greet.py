from lib.greet import greet

def test_greet_returns_greeting_for_name():
    result = greet("Alice")
    assert result == "Hello, Alice!"