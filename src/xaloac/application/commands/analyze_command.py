# xaloAC
"""Analyze Command (CQRS)"""
from uuid import UUID
from pathlib import Path
from ...domain.models.entities import AnalysisJob
from ...domain.services.analysis_service import AnalysisService

class AnalyzeCommand:
    """Command to start an analysis job"""
    
    def __init__(self, container):
        self.analysis_service = AnalysisService(
            event_bus=container.resolve('IEventBus'),
            logger=container.resolve('ILogger'),
            plugin_loader=container.resolve('IPluginLoader'),
        )
    
    async def execute(self, job_id: UUID, target_path: str) -> AnalysisJob:
        job = AnalysisJob(id=job_id, target_path=target_path)
        return await self.analysis_service.run_analysis(job)