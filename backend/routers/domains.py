from fastapi import APIRouter

router = APIRouter()

DOMAINS = [
    {
        "id": "structural",
        "name": "Structural / FEM",
        "icon": "🏗",
        "description": "Topology and sizing optimization, stress analysis, buckling",
        "algorithm": "QAOA",
        "accepted_formats": [".stl", ".step", ".iges", ".inp", ".bdf"],
        "typical_speedup": "200–600×",
    },
    {
        "id": "cfd",
        "name": "CFD / Fluids",
        "icon": "🌊",
        "description": "Pressure fields, drag/lift optimization, turbulence modeling",
        "algorithm": "HHL",
        "accepted_formats": [".stl", ".msh", ".vtk", ".cas", ".cgns"],
        "typical_speedup": "400–1200×",
    },
    {
        "id": "molecular",
        "name": "Molecular Biology",
        "icon": "🧬",
        "description": "Ground state energy, protein folding, drug-receptor binding",
        "algorithm": "VQE",
        "accepted_formats": [".pdb", ".cif", ".mol2", ".xyz", ".sdf"],
        "typical_speedup": "100–800×",
    },
    {
        "id": "architecture",
        "name": "Architecture / Layout",
        "icon": "🏛",
        "description": "Spatial adjacency, daylight, MEP routing, program optimization",
        "algorithm": "QAOA",
        "accepted_formats": [".ifc", ".dxf", ".csv", ".json", ".ghx"],
        "typical_speedup": "50–300×",
    },
]

@router.get("/")
async def get_domains():
    return DOMAINS

@router.get("/{domain_id}")
async def get_domain(domain_id: str):
    d = next((x for x in DOMAINS if x["id"] == domain_id), None)
    if not d:
        from fastapi import HTTPException
        raise HTTPException(404, "Domain not found")
    return d
