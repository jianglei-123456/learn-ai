import sqlite3
db = sqlite3.connect(r"D:\App\mimocode\data\mimocode.db")
db.row_factory = sqlite3.Row
rows = db.execute(
    "SELECT id, directory, title, time_created FROM session "
    "WHERE directory LIKE '%learn-ai%' "
    "ORDER BY time_created DESC LIMIT 20"
).fetchall()
for r in rows:
    print(f"{r['id']} | {r['directory']} | {r['title'] or '(none)'} | {r['time_created']}")
db.close()
