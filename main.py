from src.data_preprocessing import load_data, split_features_labels
from src.model_training import train_model
from src.evaluation import evaluate_model

data = load_data("data/student_data.csv")
X, y = split_features_labels(data)

model, X_test, y_test = train_model(X, y)
accuracy = evaluate_model(model, X_test, y_test)

print(f"Model Accuracy: {accuracy * 100:.2f}%")
