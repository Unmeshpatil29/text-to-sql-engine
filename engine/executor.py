import sqlite3


def run_sql(db_file, sql):
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    cursor.execute(sql)
    columns = [d[0] for d in cursor.description]   # column names
    rows = cursor.fetchall()
    conn.close()
    return columns, rows