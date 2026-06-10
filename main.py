import re
import logging
import os
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Настройка логирования
log_level = os.getenv("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
    level=log_level,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("log-analyzer")

app = FastAPI(title="DevOps Log Analyzer Microservice", version="2.0.0")

# Выражение для парсинга стандартного формата логов:
# YYYY-MM-DD HH:MM:SS LEVEL [service] message
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+"
    r"(?:\[(?P<service>[^\]]+)\]\s+)?"
    r"(?P<message>.*)$",
    re.IGNORECASE
)

class LogRequest(BaseModel):
    log_line: str

class BatchLogRequest(BaseModel):
    log_lines: List[str]

@app.get("/health")
def health_check():
    logger.debug("Healthcheck requested")
    return {"status": "healthy", "service": "log-analyzer"}

@app.post("/analyze/log")
def analyze_single_log(request: LogRequest):
    """Парсинг одной строки лога"""
    match = LOG_PATTERN.match(request.log_line.strip())
    if match:
        data = match.groupdict()
        data["level"] = data["level"].upper()
        data["is_critical"] = data["level"] in ["ERROR", "CRITICAL"]
        logger.info(f"Parsed log: level={data['level']}, critical={data['is_critical']}")
        return {"status": "parsed", "data": data}
    else:
        logger.warning(f"Failed to parse log: {request.log_line}")
        return {"status": "unparsed", "raw": request.log_line}

@app.post("/analyze/batch")
def analyze_batch_logs(request: BatchLogRequest):
    """Пакетный анализ и статистика"""
    stats = {
        "total": len(request.log_lines),
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0,
        "CRITICAL": 0,
        "DEBUG": 0,
        "unparsed": 0
    }
    
    for line in request.log_lines:
        match = LOG_PATTERN.match(line.strip())
        if match:
            level = match.groupdict()["level"].upper()
            if level in stats:
                stats[level] += 1
        else:
            stats["unparsed"] += 1
            
    logger.info(f"Batch analysis complete: {stats}")
    return {"status": "success", "statistics": stats}