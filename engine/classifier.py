def check_question(question):
    question = question.lower()
    for ch in "?,.!":
        question = question.replace(ch, "")
    words = question.split()

    if "delete" in words or "drop" in words or "update" in words:
        return "reject"
    elif "top" in words or "best" in words:
        return "ask"
    else:
        return "answer"