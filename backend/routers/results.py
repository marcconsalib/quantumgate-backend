from fastapi import APIRouter, HTTPException
from models.job_store import get_job

router = APIRouter()

@router.get("/{job_id}")
async def get_results(job_id: str):
    job = get_job(job_id.upper())
    if not job:
        raise HTTPException(404, "Job not found")
    if job["status"] != "complete":
        raise HTTPException(400, f"Job is {job['status']}, not complete yet")
    return {
        "job_id": job["id"],
        "domain": job["domain"],
        "filename": job["filename"],
        "result": job["result"],
        "runtime_seconds": None,
        "classical_equivalent": job.get("classical_equivalent", ""),
    }
