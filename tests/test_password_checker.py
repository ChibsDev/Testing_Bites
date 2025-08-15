from lib.password_checker import *
import pytest

def test_function_returns_True_if_password_length_is_8_characters():
    passwordChecker = PasswordChecker()
    result = passwordChecker.check("aardvark") # 8 characters
    assert result == True 

def test_function_returns_True_if_password_length_is_more_than_8_characters():
    passwordChecker = PasswordChecker()
    result = passwordChecker.check("aardvarks") # 9 characters 
    assert result == True

def test_function_throws_error_if_password_length_is_less_than_8_characters():
    passwordChecker = PasswordChecker()
    with pytest.raises(Exception) as e:
        passwordChecker.check("animals") # 7 characters 
    error_message = str(e.value)
    assert error_message == "Invalid password, must be 8+ characters."
