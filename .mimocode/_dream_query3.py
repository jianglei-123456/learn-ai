import sqlite3
db = sqlite3.connect(r"D:\App\mimocode\data\mimocode.db")
db.row_factory = sqlite3.Row

# Check sessions using the global project (via project_id in session or other means)
# Also check for sessions with '/' workspace root
rows = db.execute("""
    SELECT s.id, s.directory, s.title, s.time_created, p.worktree
    FROM session s
    LEFT JOIN project p ON s.project_id = p.id
    WHERE s.project_id = 'global'
    ORDER BY s.time_created DESC
""").fetchall()
print("=== Sessions with project_id='global' ===")
for r in rows:
    print(f"{r['id']} | {r['directory']} | {r['title'] or '(none)'} | {r['time_created']}")

# Also check total session count and look for any user keywords
print("\n=== Recent user messages with 'remember'/'rule'/'always' ===")
rows = db.execute("""
    SELECT m.session_id, substr(json_extract(m.data, '$.content'), 1, 200) as content
    FROM message m
    WHERE m.session_id IN (
        SELECT id FROM session WHERE project_id = 'global' ORDER BY time_created DESC
    )
    AND json_extract(m.data, '$.role') = 'user'
    AND (json_extract(m.data, '$.content') LIKE '%remember%'
      OR json_extract(m.data, '$.content') LIKE '%always%'
      OR json_extract(m.data, '$.content') LIKE '%rule%'
      OR json_extract(m.data, '$.content') LIKE '%decision%')
    LIMIT 10
""").fetchall()
for r in rows:
    print(f"  [{r['session_id']}] {r['content'][:200]}")

db.close()
