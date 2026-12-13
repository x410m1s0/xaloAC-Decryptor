# xaloAC
"""Pydantic konfigürasyon modeli"""
from pydantic import BaseModel, Field
from typing import List

class PathsModel(BaseModel):
    output_dir: str = "output"
    log_dir: str = "logs"
    temp_dir: str = "temp"

class BrowsersModel(BaseModel):
    local_state_paths: List[str]

class LoggingModel(BaseModel):
    level: str = "DEBUG"
    format: str = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    json_format: bool = False
    colored: bool = True

class PerformanceModel(BaseModel):
    max_threads: int = Field(default=4, ge=1, le=32)
    parallel_execution: bool = True

class AppConfigModel(BaseModel):
    paths: PathsModel = PathsModel()
    browsers: BrowsersModel
    logging: LoggingModel = LoggingModel()
    performance: PerformanceModel = PerformanceModel()