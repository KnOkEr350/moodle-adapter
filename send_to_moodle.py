import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

SHARED_SECRET = os.getenv("MOODLE_BRIDGE_TOKEN")
if not SHARED_SECRET:
    raise RuntimeError("MOODLE_BRIDGE_TOKEN is not set")


class GradeReport(BaseModel):
    email: str
    score: int
    assignment: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/report")
async def receive_report(report: GradeReport, x_bridge_token: str | None = Header(default=None)):
    if x_bridge_token != SHARED_SECRET:
        raise HTTPException(status_code=403, detail="Wrong token")

    print("--- NEW REPORT ---")
    print(f"Student: {report.email}")
    print(f"Assignment: {report.assignment}")
    print(f"Score: {report.score}")
    print("------------------")

    return {"status": "received", "student": report.email}
