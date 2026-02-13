from fastapi import APIRouter
from services.cost_service import estimate_downtime_cost

maintananceRouter = APIRouter()

@maintananceRouter.get("/cost")
def cost_analysis(failures: int, cost_per_hour: float, repair_time: float):
    total = estimate_downtime_cost(failures, cost_per_hour, repair_time)
    return {"annual_cost": total}
