from lib.check_codeword import check_codeword

def test_check_codeword_correct():
    assert check_codeword("horse") == "Correct! Come in."

def test_check_codeword_close():
    assert check_codeword("hope") == "Close, but nope."

def test_check_codeword_wrong():
    assert check_codeword("cat") == "WRONG!"
