import sqlite3
import pandas as pd

conn = sqlite3.connect("hospital.db")

tables = ["patients", "doctors", "appointments", "treatments", "billing"]

for name in tables:
    df = pd.read_csv(name + ".csv")
    df.to_sql(name, conn, if_exists="replace", index=False)
    print(name, len(df))

conn.close()