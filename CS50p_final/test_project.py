from project import get_types, find_synonyms, percent_to_grade

def test_get_types():
    assert get_types("fast") == ["adjective", "adjective", "adjective", "adverb", "adverb", "noun", "verb"]
    assert get_types("abcdefgh") == None

def test_find_synonyms():
    assert find_synonyms("fast", "noun") == ['abstinence', 'diet', 'fasting']

def test_percent_to_grade():
    assert percent_to_grade(95) == "A"
    assert percent_to_grade(85) == "B"
    assert percent_to_grade(20) == "F"
