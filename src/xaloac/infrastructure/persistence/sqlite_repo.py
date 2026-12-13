# xaloAC
"""SQLite Repository Implementation"""
import sqlite3, json
from typing import List, Optional
from uuid import UUID
from ...application.ports.repository import IJobRepository, IResultRepository, IReportRepository
from ...domain.models.entities import AnalysisJob, AnalysisResult, Report

class SQLiteJobRepository(IJobRepository):
    def __init__(self, db_path: str = "xaloac.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY,
                target_path TEXT,
                status TEXT,
                created_at TEXT,
                completed_at TEXT,
                errors TEXT,
                metadata TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id TEXT PRIMARY KEY,
                job_id TEXT,
                category TEXT,
                records TEXT,
                summary TEXT,
                FOREIGN KEY(job_id) REFERENCES jobs(id)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id TEXT PRIMARY KEY,
                job_id TEXT,
                format TEXT,
                path TEXT,
                created_at TEXT,
                FOREIGN KEY(job_id) REFERENCES jobs(id)
            )
        """)
        conn.commit()
        conn.close()
    
    async def save(self, job: AnalysisJob) -> None:
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT OR REPLACE INTO jobs VALUES (?,?,?,?,?,?,?)",
            (str(job.id), job.target_path, job.status.value, 
             job.created_at.isoformat(), 
             job.completed_at.isoformat() if job.completed_at else None,
             json.dumps(job.errors), json.dumps(job.metadata))
        )
        conn.commit()
        conn.close()
    
    async def get(self, job_id: UUID) -> Optional[AnalysisJob]:
        conn = sqlite3.connect(self.db_path)
        c = conn.execute("SELECT * FROM jobs WHERE id=?", (str(job_id),))
        row = c.fetchone()
        conn.close()
        if row:
            return AnalysisJob(
                id=UUID(row[0]), target_path=row[1],
                status=row[2], errors=json.loads(row[5]),
                metadata=json.loads(row[6])
            )
        return None
    
    async def list(self, limit: int = 50) -> List[AnalysisJob]:
        conn = sqlite3.connect(self.db_path)
        c = conn.execute("SELECT * FROM jobs ORDER BY created_at DESC LIMIT ?", (limit,))
        rows = c.fetchall()
        conn.close()
        return [
            AnalysisJob(id=UUID(r[0]), target_path=r[1], status=r[2])
            for r in rows
        ]
    
    async def delete(self, job_id: UUID) -> None:
        conn = sqlite3.connect(self.db_path)
        conn.execute("DELETE FROM jobs WHERE id=?", (str(job_id),))
        conn.execute("DELETE FROM results WHERE job_id=?", (str(job_id),))
        conn.execute("DELETE FROM reports WHERE job_id=?", (str(job_id),))
        conn.commit()
        conn.close()