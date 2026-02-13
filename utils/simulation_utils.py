import numpy as np

def simulate_weibull(beta, eta, samples=10000):
    return eta * np.random.weibull(beta, samples)
