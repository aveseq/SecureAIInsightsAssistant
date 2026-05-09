import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "movies.db",
    check_same_thread=False
)

def run_query(query):

    df = pd.read_sql_query(query, conn)

    return df.to_dict(
        orient="records"
    )