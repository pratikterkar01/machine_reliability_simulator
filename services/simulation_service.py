import numpy as np

def run_simulation():
    beta = 2.0
    eta = 2000
    samples = 10000

    failure_times = eta * np.random.weibull(beta, samples)
    print("Average Failure Time:", failure_times.mean())

# ===============================
# WEIBULL DISTRIBUTION
# ===============================

def calculate_weibull_reliability(time, shape, scale):
    """
    R(t) = exp(-(t/scale)^shape)
    """
    reliability = np.exp(-((time / scale) ** shape))
    return reliability


def weibull_failure_probability(time, shape, scale):
    return 1 - calculate_weibull_reliability(time, shape, scale)


# ===============================
# EXPONENTIAL DISTRIBUTION
# ===============================

def calculate_exponential_reliability(time, failure_rate):
    """
    R(t) = exp(-lambda * t)
    """
    return np.exp(-failure_rate * time)


# ===============================
# POISSON DISTRIBUTION
# ===============================

def calculate_poisson_probability(k, lam):
    """
    P(X = k)
    """
    return poisson.pmf(k, lam)


# ===============================
# BINOMIAL DISTRIBUTION
# ===============================

def calculate_binomial_probability(n, k, p):
    """
    P(X = k)
    """
    return binom.pmf(k, n, p)
