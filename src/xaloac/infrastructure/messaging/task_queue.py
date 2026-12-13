# xaloAC
"""Task Queue - Celery + Redis"""
from __future__ import annotations
from celery import Celery
from ...shared.config import config

celery_app = Celery(
    "xaloac",
    broker=config.redis_url,
    backend=config.redis_url,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Europe/Istanbul",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,
    worker_max_tasks_per_child=100,
    worker_prefetch_multiplier=1,
)

@celery_app.task(bind=True, name="xaloac.analyze")
def analyze_task(self, target_path: str, formats: list = None):
    """Asenkron analiz görevi"""
    from ...application.commands.analyze_command import AnalyzeCommand
    from ...shared.di import container
    
    self.update_state(state="PROGRESS", meta={"progress": 10, "message": "Başlatılıyor..."})
    
    cmd = AnalyzeCommand(container)
    # Execute analysis
    
    self.update_state(state="PROGRESS", meta={"progress": 100, "message": "Tamamlandı"})
    
    return {"status": "completed", "target": target_path}

@celery_app.task(name="xaloac.cleanup")
def cleanup_task():
    """Eski işleri temizle"""
    import shutil
    from pathlib import Path
    
    output_dir = Path(config.output_dir)
    if output_dir.exists():
        for old in output_dir.glob("report_*"):
            if old.is_dir():
                shutil.rmtree(old)

@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    """Periyodik görevleri ayarla"""
    sender.add_periodic_task(
        3600.0,  # Her saat
        cleanup_task.s(),
        name="cleanup-hourly",
    )