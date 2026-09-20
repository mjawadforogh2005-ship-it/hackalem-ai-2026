from fastapi import APIRouter, HTTPException, Depends, Request
from schemas.agent_schema import AgentRequest, AgentResponse, ToolCallInfo
from agents.tool_agent import run_agent
from auth.routes import get_current_user
from db.models import User

router = APIRouter()


@router.post("/agent/run", response_model=AgentResponse)
async def run_agent_endpoint(
    req: AgentRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
):
    # rate limit از slowapi خودکار اعمال می‌شود
    try:
        result = run_agent(req.prompt)
        return AgentResponse(
            result=result["result"],
            tools_used=[ToolCallInfo(**t) for t in result["tools_used"]],
            status=result["status"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
def health():
    return {"status": "healthy"}