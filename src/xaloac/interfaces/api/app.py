# xaloAC
"""FastAPI REST API"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4
from ...application.commands.analyze_command import AnalyzeCommand
from ...application.queries.result_query import ResultQuery
from ...shared.di import container

app = FastAPI(
    title="XALOAC Enterprise API",
    version="9.0.0",
    description="Enterprise Chromium Forensics Platform",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    target_path: str = Field(..., description="Path to browser profile or database file")
    webhook_url: Optional[str] = None
    report_formats: list[str] = Field(default=["html", "json"])

class AnalyzeResponse(BaseModel):
    job_id: str
    status: str
    message: str

class JobStatus(BaseModel):
    job_id: str
    status: str
    progress: float = 0.0
    results: Optional[dict] = None

@app.get("/api/health")
async def health():
    return {"status": "healthy", "version": "9.0.0"}

@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest, background_tasks: BackgroundTasks):
    cmd = AnalyzeCommand(container)
    job_id = str(uuid4())
    background_tasks.add_task(cmd.execute, job_id, request.target_path)
    return AnalyzeResponse(job_id=job_id, status="pending", message="Analysis started")

@app.get("/api/jobs/{job_id}", response_model=JobStatus)
async def get_job(job_id: str):
    query = ResultQuery(container)
    result = await query.get_job_status(UUID(job_id))
    if not result:
        raise HTTPException(status_code=404, detail="Job not found")
    return result

@app.get("/api/jobs/{job_id}/download/{format}")
async def download_report(job_id: str, format: str):
    query = ResultQuery(container)
    path = await query.get_report_path(UUID(job_id), format)
    if not path:
        raise HTTPException(status_code=404, detail="Report not found")
    from fastapi.responses import FileResponse
    return FileResponse(path)

def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()