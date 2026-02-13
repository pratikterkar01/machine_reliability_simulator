from pydantic import BaseModel

class SensorData(BaseModel):
    temperature: float
    vibration: float
    load: float
    rpm: float
