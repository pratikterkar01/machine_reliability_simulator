from fastapi import APIRouter
from services.reliability_service import (
    weibull_reliability,
    exponential_reliability,
)

relibalityRouter = APIRouter(prefix="/reliability", tags=["Reliability"])

@relibalityRouter.get("/weibull")
def get_weibull(time: float, shape: float, scale: float):
    result = weibull_reliability(time, shape, scale)
    return {"reliability": result}


@relibalityRouter.get("/exponential")
def get_exponential(time: float, failure_rate: float):
    result = exponential_reliability(time, failure_rate)
    return {"reliability": result}
