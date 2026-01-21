import sqlite3

conn = sqlite3.connect("voting.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS voters (
    voter_id TEXT PRIMARY KEY,
    face_registered INTEGER DEFAULT 0,
    vote_allowed INTEGER DEFAULT 0,
    has_voted INTEGER DEFAULT 0
)
""")

conn.commit()

