import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("hospital.db")

sql = """
SELECT t.treatment_type, SUM(b.amount) AS total
FROM billing b
JOIN treatments t ON b.treatment_id = t.treatment_id
GROUP BY t.treatment_type
ORDER BY total DESC
"""

df = pd.read_sql(sql, conn)
print(df)
df.plot(kind="bar", x="treatment_type", y="total", legend=False, title="Total billed by treatment")
plt.tight_layout()
plt.savefig("chart.png")
plt.show()
conn.close()