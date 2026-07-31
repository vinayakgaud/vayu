from fastapi import APIRouter
from api.app.schemas.runtime import ExecuteRequest

from vayu.core.runtime.runtime import Runtime

router = APIRouter()
runtime = Runtime()

@router.post("/execute")
async def execute(request: ExecuteRequest):
    print("=" * 50)
    print("1. API Request Received")

    runtime = Runtime()

    print("2. Calling Runtime")

    result = runtime.execute(request.goal)

    print("3. Runtime Returned")

    return {
        "status": "completed",
        "result": result,
    }
