from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, HTTPException
from models.job_store import create_job, list_jobs, get_job
from services.quantum_solver import run_quantum_job
import json

router = APIRouter()

VALID_DOMAINS = ["structural", "cfd", "molecular", "architecture"]

@router.post("/submit")
async def submit_job(
    background_tasks: BackgroundTasks,
    domain: str = Form(...),
    solver: str = Form("auto"),
    shots: int = Form(4096),
    precision: int = Form(3),
    file: UploadFile = File(None),
):
    if domain not in VALID_DOMAINS:
        raise HTTPException(400, f"Domain must be one of {VALID_DOMAINS}")

    filename = file.filename if file else "demo_model.stl"
    params = {"shots": shots, "precision": precision, "solver": solver}

    job = create_job(domain=domain, solver=solver, filename=filename, params=params)
    background_tasks.add_task(run_quantum_job, job["id"], domain, filename, params)

    return {"job_id": job["id"], "status": "queued", "message": f"Job {job['id']} submitted to quantum backend"}

@router.get("/")
async def get_all_jobs():
    return list_jobs()

@router.get("/{job_id}")
async def get_job_detail(job_id: str):
    job = get_job(job_id.upper())
    if not job:
        raise HTTPException(404, "Job not found")
    return job

@router.delete("/{job_id}")
async def cancel_job(job_id: str):
    from models.job_store import update_job, get_job
    job = get_job(job_id.upper())
    if not job:
        raise HTTPException(404, "Job not found")
    if job["status"] in ["complete", "error"]:
        raise HTTPException(400, "Cannot cancel completed job")
    update_job(job_id.upper(), {"status": "cancelled"})
    return {"message": f"Job {job_id} cancelled"}
