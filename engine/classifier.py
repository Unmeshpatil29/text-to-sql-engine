def clean_words(question):
    question = question.lower()
    for ch in "?,.!":
        question = question.replace(ch, "")
    return question.split()


def check_question(question):
    words = clean_words(question)

    if "delete" in words or "drop" in words or "update" in words:
        return "reject"
    elif "top" in words or "best" in words:
        return "ask"
    else:
        return "answer"