from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "files_changed",
    "lines_added",
    "lines_deleted",
    "prev_failures",
]
TARGET = "failed"


def compute_metrics(
    y_true: pd.Series, y_pred: pd.Series
) -> dict[str, float]:
    """Calculate precision, recall, and false alarm rate (FPR)."""
    precision = float(
        precision_score(y_true, y_pred, zero_division=0)
    )
    recall = float(recall_score(y_true, y_pred, zero_division=0))

    tn, fp, _, _ = confusion_matrix(
        y_true, y_pred, labels=[0, 1]
    ).ravel()
    denom = fp + tn
    false_alarm_rate = float(fp / denom) if denom > 0 else 0.0

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "false_alarm_rate": round(false_alarm_rate, 4),
    }


def main() -> None:
    ml_dir = Path("ml")
    data_path = ml_dir / "build_history.csv"
    df = pd.read_csv(data_path)

    x_data = df[FEATURES]
    y_data = df[TARGET]

    x_train, x_test, y_train, y_test = train_test_split(
        x_data,
        y_data,
        test_size=0.25,
        stratify=y_data,
        random_state=42,
    )

    log_reg = make_pipeline(
        StandardScaler(),
        LogisticRegression(random_state=42, max_iter=1000),
    )
    log_reg.fit(x_train, y_train)
    lr_preds = log_reg.predict(x_test)
    lr_metrics = compute_metrics(y_test, lr_preds)

    rf_model = RandomForestClassifier(
        n_estimators=100, random_state=42
    )
    rf_model.fit(x_train, y_train)
    rf_preds = rf_model.predict(x_test)
    rf_metrics = compute_metrics(y_test, rf_preds)

    joblib.dump(log_reg, ml_dir / "model.joblib")

    print("Logistic Regression:", lr_metrics)
    print("Random Forest:      ", rf_metrics)
    print(f"Saved Logistic Regression model to {ml_dir / 'model.joblib'}")


if __name__ == "__main__":
    main()
