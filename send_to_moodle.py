from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel
import os

app = FastAPI()
SHARED_SECRET = os.getenv("MOODLE_BRIDGE_TOKEN")
if not SHARED_SECRET:
    raise RuntimeError("MOODLE_BRIDGE_TOKEN is not set")

class GradeReport(BaseModel):
    email: str
    score: int
    assignment: str

@app.post("/report")
async def receive_report(request: Request, report: GradeReport, x_bridge_token: str = Header(None)):
    if x_bridge_token != SHARED_SECRET:
        raise HTTPException(status_code=403, detail="Wrong token")

    raw = await request.body()
    print("RAW BODY:", raw.decode("utf-8", errors="ignore"))
    print("PARSED:", report.model_dump())

    return {"status": "received", "student": report.email}
