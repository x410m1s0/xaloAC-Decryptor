# xaloAC
"""PostgreSQL Repository - Türk mühendisliği"""
from __future__ import annotations
from typing import List, Optional
from uuid import UUID
import asyncpg
from ...application.ports.repository import IJobRepository, IResultRepository, IReportRepository
from ...domain.models.entities import AnalysisJob, AnalysisResult, Report

class PostgresJobRepository(IJobRepository):
    """PostgreSQL tabanlı iş deposu"""
    
    def __init__(self, dsn: str = "postgresql://xaloac:xaloac@localhost:5432/xaloac"):
        self.dsn = dsn
        self._pool: Optional[asyncpg.Pool] = None
    
    async def _get_pool(self) -> asyncpg.Pool:
        if self._pool is None:
            self._pool = await asyncpg.create_pool(self.dsn, min_size=2, max_size=10)
        return self._pool
    
    async def save(self, job: AnalysisJob) -> None:
        pool = await self._get_pool()
        async with pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO jobs (id, target_path, status, created_at, completed_at, errors, metadata)
                VALUES ($1, $2, $3, $4, $5, $6, $7)
                ON CONFLICT (id) DO UPDATE SET
                    status = EXCLUDED.status,
                    completed_at = EXCLUDED.completed_at,
                    errors = EXCLUDED.errors,
                    metadata = EXCLUDED.metadata
            """, str(job.id), job.target_path, job.status.value,
                job.created_at, job.completed_at,
                job.errors, job.metadata)
    
    async def get(self, job_id: UUID) -> Optional[AnalysisJob]:
        pool = await self._get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow("SELECT * FROM jobs WHERE id = $1", str(job_id))
            if row:
                return AnalysisJob(
                    id=UUID(row['id']),
                    target_path=row['target_path'],
                    status=row['status'],
                    errors=row['errors'],
                    metadata=row['metadata']
                )
        return None
    
    async def list(self, limit: int = 50) -> List[AnalysisJob]:
        pool = await self._get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                "SELECT * FROM jobs ORDER BY created_at DESC LIMIT $1", limit
            )
            return [AnalysisJob(
                id=UUID(r['id']), target_path=r['target_path'], status=r['status']
            ) for r in rows]
    
    async def delete(self, job_id: UUID) -> None:
        pool = await self._get_pool()
        async with pool.acquire() as conn:
            await conn.execute("DELETE FROM jobs WHERE id = $1", str(job_id))