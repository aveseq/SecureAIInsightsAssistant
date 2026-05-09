import sqlite3
import pandas as pd
import os

DB_NAME = "movies.db"

conn = sqlite3.connect(DB_NAME)

files = [
    "movies.csv",
    "viewers.csv",
    "watch_activity.csv",
    "reviews.csv",
    "marketing_spend.csv",
    "regional_performance.csv"
]

for file in files:

    path = os.path.join("data", file)

    print("Loading:", path)

    df = pd.read_csv(path)

    table = file.replace(".csv", "")

    df.to_sql(
        table,
        conn,
        if_exists="replace",
        index=False
    )

    print("Loaded:", table)

conn.close()

print("\nDatabase created successfully")