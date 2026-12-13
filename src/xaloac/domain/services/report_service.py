# xaloAC
"""Report generation domain service"""
from typing import List
from pathlib import Path
from ..models.entities import AnalysisJob, Report
from ..models.enums import ReportFormat
from ..events.domain_events import ReportGenerated

class ReportService:
    """Domain service for report generation"""
    
    def __init__(self, event_bus, logger, plugin_loader):
        self.event_bus = event_bus
        self.logger = logger
        self.plugin_loader = plugin_loader
    
    async def generate_reports(self, job: AnalysisJob, formats: List[str], output_dir: Path) -> List[Report]:
        """Generate reports in specified formats"""
        reporters = self.plugin_loader.load_reporters()
        reports = []
        
        for fmt in formats:
            reporter = reporters.get(fmt)
            if not reporter:
                self.logger.warning(f"No reporter for format: {fmt}")
                continue
            
            try:
                self.logger.info(f"Generating {fmt} report...")
                
                data = {r.category: {"records": r.records, "summary": r.summary} for r in job.results}
                path = reporter.generate(data, output_dir)
                
                report = Report(job_id=job.id, format=fmt, path=str(path))
                reports.append(report)
                
                await self.event_bus.publish(ReportGenerated(
                    job_id=job.id,
                    report_path=str(path),
                    format=fmt,
                ))
            except Exception as e:
                self.logger.error(f"Reporter {fmt} failed: {e}")
        
        return reports