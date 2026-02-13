import numpy as np

def weibull_reliability(time: float, shape: float, scale: float):
    return float(np.exp(-((time / scale) ** shape)))

def exponential_reliability(time: float, failure_rate: float):
    return float(np.exp(-failure_rate * time))
