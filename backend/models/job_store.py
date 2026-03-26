"""
In-memory job store. Replace with Redis or Postgres for production.
"""
from datetime import datetime
import uuid

jobs_db = {}

def create_job(domain: str, solver: str, filename: str, params: dict) -> dict:
    job_id = str(uuid.uuid4())[:8].upper()
    job = {
        "id": job_id,
        "domain": domain,
        "solver": solver,
        "filename": filename,
        "params": params,
        "status": "queued",
        "progress": 0,
        "created_at": datetime.utcnow().isoformat(),
        "started_at": None,
        "completed_at": None,
        "result": None,
        "error": None,
        "steps": [
            {"name": "Job received & validated", "status": "done"},
            {"name": "Problem encoded to quantum circuit", "status": "pending"},
            {"name": "Transpiled for backend", "status": "pending"},
            {"name": "Executing on QPU", "status": "pending"},
            {"name": "Error mitigation (ZNE)", "status": "pending"},
            {"name": "Classical post-processing", "status": "pending"},
            {"name": "Results ready", "status": "pending"},
        ],
        "backend": "QASM Simulator",
        "qubits_used": 0,
        "circuit_depth": 0,
        "shots": params.get("shots", 4096),
        "classical_equivalent": "",
    }
    jobs_db[job_id] = job
    return job

def get_job(job_id: str) -> dict | None:
    return jobs_db.get(job_id)

def update_job(job_id: str, updates: dict):
    if job_id in jobs_db:
        jobs_db[job_id].update(updates)

def list_jobs() -> list:
    return sorted(jobs_db.values(), key=lambda j: j["created_at"], reverse=True)
