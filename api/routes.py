from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class AgentRequest(BaseModel):
    prompt: str

class AgentResponse(BaseModel):
    result: str
    status: str

@router.post("/agent/run", response_model=AgentResponse)
async def run_agent(req: AgentRequest):
    try:
        # بعداً اینجا ایجنت را صدا می‌زنیم
        result = f"Echo: {req.prompt}"
        return AgentResponse(result=result, status="success")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
def health():
    return {"status": "healthy"}