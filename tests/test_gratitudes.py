from lib.gratitudes import Gratitudes

# Initially, returns an empty list of gratitudes

def test_gratitudes_equals_empty_list():
    gratitude = Gratitudes()

    result = gratitude.gratitudes
    assert result == []


# Test to see if the add function appends new gratitude to gratitdues list

def test_gratitude_is_added_to_gratitudes_list():
    gratitude = Gratitudes()
    gratitude.add("Life")
    result = gratitude.gratitudes
    assert result == ["Life"]

# Test the format method appends gratitudes to string
def test_gratitude_is_appended_formatted_string():
    gratitude = Gratitudes()
    gratitude.add("Life")
    gratitude.add("Family")
    gratitude.add("Friends")

    result = gratitude.format()

    assert result == "Be grateful for: Life, Family, Friends"
 
