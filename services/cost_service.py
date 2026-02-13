def estimate_downtime_cost(failures, cost_per_hour, repair_time):
    return failures * cost_per_hour * repair_time
