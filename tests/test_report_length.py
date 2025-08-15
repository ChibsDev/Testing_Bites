from lib.report_length import report_length

def test_correct_length_returned():
    result = report_length('dog')
    assert result == f"This string was 3 characters long."