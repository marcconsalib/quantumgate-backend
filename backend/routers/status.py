from fastapi import APIRouter, HTTPException
from models.job_store import get_job

router = APIRouter()

@router.get("/{job_id}")
async def get_status(job_id: str):
    job = get_job(job_id.upper())
    if not job:
        raise HTTPException(404, "Job not found")
    return {
        "job_id": job["id"],
        "status": job["status"],
        "progress": job["progress"],
        "steps": job["steps"],
        "backend": job.get("backend", ""),
        "qubits_used": job.get("qubits_used", 0),
        "circuit_depth": job.get("circuit_depth", 0),
        "started_at": job.get("started_at"),
        "completed_at": job.get("completed_at"),
    }
