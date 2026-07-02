from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from engine.master_equation import execute_master_formula
from engine.smart_contract import calculate_micro_royalty, validate_rights

app = FastAPI(title="Bharat Next Big Music App", description="Master Formula API")
app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    seed: str
    audience_multiplier: float
    duration_minutes: float

@app.get("/")
def read_root():
    return {"message": "Welcome to the Infinite Music Engine API"}

@app.post("/generate")
def generate_music(request: GenerateRequest):
    # The Smart Contract Ledger Gate
    # 1. Validate Cryptographic Key (Simulating access token)
    public_key = "simulated_client_key_1234567890123456789012345678901234567890123" # length 64
    if not validate_rights(public_key, environment="commercial"):
        raise HTTPException(status_code=403, detail="Rights validation failed. Deny Decryption.")

    # 2. Calculate Royalty and Execute Smart Contract
    stem_density = 3 # Simulated Swara, Synth, Bass
    royalty = calculate_micro_royalty(request.audience_multiplier, stem_density, request.duration_minutes)

    # 3. Execute Master Formula (Volatile RAM Assembly, FFT, Routing, Crypto Hash)
    result = execute_master_formula(request.seed, request.duration_minutes, public_key)
    
    return {
        "status": "success",
        "message": f"Generated infinite permutation for seed '{request.seed}'",
        "micro_royalty_computed": royalty,
        "schema": result["catalog_block"],
        "audio_visualization_data": result["audio_sample"],
        "audio_url": result.get("audio_url")
    }
