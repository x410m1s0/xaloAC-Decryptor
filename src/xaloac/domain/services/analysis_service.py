# xaloAC
"""Core analysis domain service"""
from typing import List, Optional
from pathlib import Path
from ..models.entities import AnalysisJob, AnalysisResult, AnalysisStatus
from ..models.enums import BrowserType
from ..events.domain_events import AnalysisStarted, AnalysisCompleted, AnalysisFailed

class AnalysisService:
    """Domain service for orchestrating analysis"""
    
    def __init__(self, event_bus, logger, plugin_loader):
        self.event_bus = event_bus
        self.logger = logger
        self.plugin_loader = plugin_loader
    
    async def run_analysis(self, job: AnalysisJob) -> AnalysisJob:
        """Run a complete analysis job"""
        job.start()
        await self.event_bus.publish(AnalysisStarted(job_id=job.id, target_path=job.target_path))
        
        try:
            target = Path(job.target_path)
            if not target.exists():
                raise FileNotFoundError(f"Target not found: {job.target_path}")
            
            analyzers = self.plugin_loader.load_analyzers()
            results = []
            
            for category, analyzer in analyzers.items():
                try:
                    self.logger.info(f"Running analyzer: {category}")
                    result_data = analyzer.analyze(target)
                    result = AnalysisResult(
                        category=category,
                        records=result_data.get("records", []),
                        summary=result_data.get("summary", {}),
                        job_id=job.id,
                    )
                    results.append(result)
                    job.results.append(result)
                except Exception as e:
                    self.logger.error(f"Analyzer {category} failed: {e}")
                    job.errors.append(f"{category}: {str(e)}")
            
            if job.errors and not results:
                job.fail("All analyzers failed")
                await self.event_bus.publish(AnalysisFailed(job_id=job.id, error=job.errors[0]))
            else:
                job.complete()
                await self.event_bus.publish(AnalysisCompleted(
                    job_id=job.id,
                    total_passwords=sum(len(r.records) for r in results if r.category == "login_data"),
                    total_cookies=sum(len(r.records) for r in results if r.category == "cookies"),
                    total_cards=sum(len(r.records) for r in results if r.category == "web_data"),
                    duration_ms=0,
                ))
            
            return job
            
        except Exception as e:
            job.fail(str(e))
            await self.event_bus.publish(AnalysisFailed(job_id=job.id, error=str(e)))
            return job