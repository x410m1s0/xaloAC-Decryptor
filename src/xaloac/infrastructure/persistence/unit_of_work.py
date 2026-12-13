# xaloAC
"""Unit of Work Pattern"""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import AsyncContextManager
from ...application.ports.repository import IJobRepository, IResultRepository, IReportRepository

class IUnitOfWork(ABC):
    """İş birimi arayüzü"""
    jobs: IJobRepository
    results: IResultRepository
    reports: IReportRepository
    
    @abstractmethod
    async def commit(self) -> None: ...
    
    @abstractmethod
    async def rollback(self) -> None: ...
    
    @abstractmethod
    async def __aenter__(self) -> 'IUnitOfWork': ...
    
    @abstractmethod
    async def __aexit__(self, *args) -> None: ...

class SqliteUnitOfWork(IUnitOfWork):
    """SQLite iş birimi"""
    
    def __init__(self, db_path: str):
        from .sqlite_repo import SQLiteJobRepository
        self.jobs = SQLiteJobRepository(db_path)
        self.results = None  # Implement if needed
        self.reports = None  # Implement if needed
    
    async def commit(self) -> None:
        pass  # SQLite auto-commits
    
    async def rollback(self) -> None:
        pass
    
    async def __aenter__(self):
        return self
    
    async def __aexit__(self, *args):
        pass

class PostgresUnitOfWork(IUnitOfWork):
    """PostgreSQL iş birimi"""
    
    def __init__(self, dsn: str):
        from .postgres_repo import PostgresJobRepository
        self._dsn = dsn
        self._conn = None
        self._transaction = None
        self.jobs = None
        self.results = None
        self.reports = None
    
    async def __aenter__(self):
        import asyncpg
        self._conn = await asyncpg.connect(self._dsn)
        self._transaction = self._conn.transaction()
        await self._transaction.start()
        self.jobs = PostgresJobRepository(self._dsn)
        return self
    
    async def __aexit__(self, *args):
        if self._transaction:
            if args[0] is None:
                await self._transaction.commit()
            else:
                await self._transaction.rollback()
        if self._conn:
            await self._conn.close()
    
    async def commit(self):
        if self._transaction:
            await self._transaction.commit()
    
    async def rollback(self):
        if self._transaction:
            await self._transaction.rollback()