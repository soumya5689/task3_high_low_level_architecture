# main.py

from fastapi import FastAPI
from pydantic import BaseModel

from architecture.pipeline import generate_architecture

app = FastAPI(title="High-Level → Low-Level Architecture Generator")

class RequirementInput(BaseModel):
    requirement: str


@app.post("/generate-architecture")
def generate(req: RequirementInput):
    result = generate_architecture(req.requirement)
    return result
