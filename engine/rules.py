from engine.classifier import check_question, clean_words


def find_table(words, schema):
    for table in schema:
        if table in words:
            return table
    return None


def build_sql(question, schema):
    decision = check_question(question)

    # 1. REJECT
    if decision == "reject":
        return {"action": "reject",
                "message": "Sorry, I can only read data. I can't change it."}

    # 2. ASK
    if decision == "ask":
        return {"action": "ask",
                "message": "Top or best by what? For example: by order amount?"}

    # 3. ANSWER (but first, does the table exist?)
    words = clean_words(question)
    table = find_table(words, schema)

    if table is None:
        tables = ", ".join(schema.keys())
        return {"action": "reject",
                "message": "I couldn't find that in the database. Available tables: " + tables}

    if "count" in words or ("how" in words and "many" in words):
        sql = f"SELECT COUNT(*) FROM {table}"
    else:
        sql = f"SELECT * FROM {table}"

    return {"action": "answer", "sql": sql}