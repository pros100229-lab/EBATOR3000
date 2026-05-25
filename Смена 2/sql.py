import json
import sqlite3 as sql
import pandas as pd

with open('./Заказчики.json', encoding='utf-8') as f:
    data = json.load(f)

df = pd.DataFrame(data)
conn = sql.connect('DB')

df.to_sql(
    name="Order_Company",
    con=conn,
    if_exists='replace',
    index=False
)

conn.close()

#Запуск: в терминале ввести: pip install pandas, затем: python sql.py