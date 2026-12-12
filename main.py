from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from analyzer import analyze_incident
from schemas import IncidentAnalysis

app = FastAPI(title="Huawei AIOps Network RCA Analyzer",
    description="Local LLM-powered Root Cause Analysis for Huawei VRP network incidents",
    version="1.0.0",
    )

class logInput(BaseModel):
    log_text: str
@app.get("/")
def health_check():
    return {"status": "running", "model": "qwen2.5:7b"}


@app.post("/analyze-file", response_model=IncidentAnalysis)
async def analyze_log_file(file: UploadFile = File(...)):
    try:
        content = await file.read()
        log_text = content.decode("utf-8")
        return analyze_incident(log_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-text", response_model=IncidentAnalysis)
def analyze_log_text(payload: logInput):
    try:
        return analyze_incident(payload.log_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))