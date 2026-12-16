from engine.classifier import check_question, clean_words


def test_clean_words_removes_punctuation():
    assert clean_words("Who are the top?") == ["who", "are", "the", "top"]


def test_delete_is_rejected():
    assert check_question("Delete all users") == "reject"


def test_vague_top_is_asked():
    assert check_question("Show top customers") == "ask"


def test_normal_question_is_answered():
    assert check_question("Show all customers") == "answer"


def test_laptop_is_not_treated_as_top():
    assert check_question("Show me laptop sales") == "answer"