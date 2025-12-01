from fastapi import FastAPI, UploadFile, File
from app.threat_analyzer import analyze_logs

app = FastAPI(
    title="Security Threat Analyzer Agent",
    description="AI agent to detect and classify security threats from logs",
    version="1.0"
)

@app.get("/")
def read_root():
    return {"message": "Security Threat Analyzer Agent is running!"}

@app.post("/scan-logs")
async def scan_logs(file: UploadFile = File(...)):
    """
    Accepts a text file (logs) and returns detected threats in JSON
    """
    contents = await file.read()
    log_text = contents.decode("utf-8")
    result = analyze_logs(log_text)
    return result
