from sklearn.ensemble import IsolationForest
import pandas as pd

def detect_anomaly(data):

    model = IsolationForest()

    df = pd.DataFrame(data)

    model.fit(df)

    return model.predict(df)