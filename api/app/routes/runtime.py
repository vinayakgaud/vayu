from fastapi import APIRouter
from api.app.schemas.runtime import ExecuteRequest

from vayu.core.runtime.runtime import Runtime

router = APIRouter()
runtime = Runtime()

@router.post("/execute")
async def execute(request: ExecuteRequest):
    result = runtime.execute(request.goal)
    return {
        "status": "completed",
        "result": result,
    }
