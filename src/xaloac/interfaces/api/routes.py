# xaloAC
"""API Routes"""
from fastapi import APIRouter, BackgroundTasks, HTTPException, UploadFile, File
from typing import List, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel
from .schemas import JobResponse, PluginInfo
from ...application.commands.analyze_command import AnalyzeCommand
from ...application.queries.result_query import ResultQuery
from ...shared.di import container

router = APIRouter(prefix="/api/v1")

@router.post("/analyze", response_model=JobResponse)
async def start_analysis(target: str, formats: str = "html,json"):
    cmd = AnalyzeCommand(container)
    job_id = uuid4()
    # Start in background
    return JobResponse(job_id=str(job_id), status="started")

@router.get("/jobs/{job_id}")
async def get_job(job_id: str):
    query = ResultQuery(container)
    result = await query.get_job_status(UUID(job_id))
    if not result:
        raise HTTPException(404, "Job not found")
    return result

@router.get("/jobs/{job_id}/download/{format}")
async def download_report(job_id: str, format: str):
    from fastapi.responses import FileResponse
    query = ResultQuery(container)
    path = await query.get_report_path(UUID(job_id), format)
    if not path:
        raise HTTPException(404, "Report not found")
    return FileResponse(path)

@router.get("/plugins", response_model=List[PluginInfo])
async def list_plugins():
    return []

@router.post("/plugins/install/{name}")
async def install_plugin(name: str):
    return {"status": "installed", "name": name}

@router.delete("/plugins/{name}")
async def uninstall_plugin(name: str):
    return {"status": "uninstalled", "name": name}

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload a browser database file for analysis"""
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix=".db") as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name
    
    # Start analysis on uploaded file
    return {"file": file.filename, "size": len(content), "job_id": str(uuid4())}