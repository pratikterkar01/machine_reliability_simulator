from pydantic import BaseModel

class WeibullParams(BaseModel):
    beta: float
    eta: float
    time: float
