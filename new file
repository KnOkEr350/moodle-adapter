from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()


SHARED_SECRET = "super-secret-pass"

class GradeReport(BaseModel):
    email: str
    score: int
    assignment: str

@app.post("/report")
async def receive_report(report: GradeReport, x_bridge_token: str = Header(None)):
    if x_bridge_token != SHARED_SECRET:
        raise HTTPException(status_code=403, detail="Wrong token")

    print(f"Студент: {report.email}")
    print(f"Задание: {report.assignment}")
    print(f"Оценка: {report.score}")
    
    return {"status": "received", "student": report.email}