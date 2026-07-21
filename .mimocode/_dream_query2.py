import sqlite3, json

db = sqlite3.connect(r"D:\App\mimocode\data\mimocode.db")
db.row_factory = sqlite3.Row

# First, check the project table
print("=== PROJECT TABLE ===")
try:
    rows = db.execute("SELECT * FROM project LIMIT 20").fetchall()
    for r in rows:
        print(dict(r))
except Exception as e:
    print(f"project table: {e}")

# Query messages for the "精简AGENT.md" session
print("\n=== SESSION: ses_082669691ffeDnDHQ713DSjW9N ===")
rows = db.execute("""
    SELECT m.id, m.agent_id, 
           json_extract(m.data, '$.role') as role,
           json_extract(p.data, '$.type') as part_type,
           json_extract(p.data, '$.tool') as tool,
           substr(p.data, 1, 300) as preview
    FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = 'ses_082669691ffeDnDHQ713DSjW9N'
      AND json_extract(m.data, '$.role') IN ('user', 'assistant')
    ORDER BY m.time_created, p.time_created
""").fetchall()
for r in rows:
    print(f"\n--- msg {r['id']} role={r['role']} agent={r['agent_id']} ---")
    print(f"  part_type={r['part_type']} tool={r['tool']}")
    print(f"  preview: {r['preview'][:300]}")

# Query for the checkpoint-writer session
print("\n=== SESSION: ses_0826670d9ffe95EqGEpYfGX60O ===")
rows = db.execute("""
    SELECT m.id, m.agent_id, 
           json_extract(m.data, '$.role') as role,
           json_extract(p.data, '$.type') as part_type,
           json_extract(p.data, '$.tool') as tool,
           substr(p.data, 1, 300) as preview
    FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = 'ses_0826670d9ffe95EqGEpYfGX60O'
      AND json_extract(m.data, '$.role') IN ('user', 'assistant')
    ORDER BY m.time_created, p.time_created
""").fetchall()
for r in rows:
    print(f"\n--- msg {r['id']} role={r['role']} agent={r['agent_id']} ---")
    print(f"  part_type={r['part_type']} tool={r['tool']}")
    print(f"  preview: {r['preview'][:300]}")

db.close()
