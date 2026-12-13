# xaloAC
"""Database migration script"""
import sqlite3
from pathlib import Path

def migrate():
    db_path = Path("xaloac.db")
    conn = sqlite3.connect(str(db_path))
    
    # Create tables
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY,
            target_path TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TEXT NOT NULL,
            completed_at TEXT,
            errors TEXT DEFAULT '[]',
            metadata TEXT DEFAULT '{}'
        );
        
        CREATE TABLE IF NOT EXISTS results (
            id TEXT PRIMARY KEY,
            job_id TEXT NOT NULL,
            category TEXT NOT NULL,
            records TEXT DEFAULT '[]',
            summary TEXT DEFAULT '{}',
            FOREIGN KEY(job_id) REFERENCES jobs(id) ON DELETE CASCADE
        );
        
        CREATE TABLE IF NOT EXISTS reports (
            id TEXT PRIMARY KEY,
            job_id TEXT NOT NULL,
            format TEXT NOT NULL,
            path TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY(job_id) REFERENCES jobs(id) ON DELETE CASCADE
        );
        
        CREATE INDEX IF NOT EXISTS idx_results_job ON results(job_id);
        CREATE INDEX IF NOT EXISTS idx_reports_job ON reports(job_id);
        CREATE INDEX IF NOT EXISTS idx_jobs_status ON jobs(status);
    """)
    
    conn.commit()
    conn.close()
    print("Migration complete.")

if __name__ == "__main__":
    migrate()