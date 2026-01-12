import pandas as pd

def load_data(path):
    data = pd.read_csv(path)
    return data

def split_features_labels(data):
    X = data.drop("final_result", axis=1)
    y = data["final_result"]
    return X, y
