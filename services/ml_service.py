from sklearn.ensemble import RandomForestClassifier

def train_failure_model(data):
    X = data[["temperature", "vibration", "load", "rpm"]]
    y = data["failure"]

    model = RandomForestClassifier()
    model.fit(X, y)
    return model
