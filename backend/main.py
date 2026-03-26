from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import uuid
import asyncio
from datetime import datetime
from routers import jobs, status, results, domains

app = FastAPI(
    title="QORE Quantum Computing Platform",
    description="Background quantum offload for engineering and science workflows",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs.router, prefix="/api/jobs", tags=["Jobs"])
app.include_router(status.router, prefix="/api/status", tags=["Status"])
app.include_router(results.router, prefix="/api/results", tags=["Results"])
app.include_router(domains.router, prefix="/api/domains", tags=["Domains"])

@app.get("/")
async def root():
    return {"service": "QORE", "status": "online", "version": "1.0.0"}

@app.get("/api/health")
async def health():
    return {
        "status": "online",
        "qpu_backends": [
            {"name": "IBM Eagle", "qubits": 127, "status": "online"},
            {"name": "QASM Simulator", "qubits": 32, "status": "online"},
        ],
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
