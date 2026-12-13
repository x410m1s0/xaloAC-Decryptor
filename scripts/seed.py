# xaloAC
"""Database seed script - sample data for development"""
import sqlite3, json, uuid
from datetime import datetime
from pathlib import Path

def seed():
    db_path = Path("xaloac.db")
    conn = sqlite3.connect(str(db_path))
    
    # Sample jobs
    job_id = str(uuid.uuid4())
    now = datetime.now().isoformat()
    
    conn.execute(
        "INSERT INTO jobs VALUES (?,?,?,?,?,?,?)",
        (job_id, "C:\\Users\\Test\\AppData\\Local\\Google\\Chrome\\User Data",
         "completed", now, now, "[]", '{"browser":"Chrome"}')
    )
    
    conn.execute(
        "INSERT INTO results VALUES (?,?,?,?,?)",
        (str(uuid.uuid4()), job_id, "login_data",
         json.dumps([{"url": "https://example.com", "username": "testuser", "password": "testpass"}]),
         '{"total":1,"cracked":1}')
    )
    
    conn.commit()
    conn.close()
    print(f"Seeded with job: {job_id}")

if __name__ == "__main__":
    seed()