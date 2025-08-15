from lib.string_builder import StringBuilder

def test_string_builder_builds_string():
    string_builder = StringBuilder()
    string_builder.add("lady")
    string_builder.add("bug")
    result = f"{string_builder.output()} is {string_builder.size()} characters long"
    assert result == "ladybug is 7 characters long"