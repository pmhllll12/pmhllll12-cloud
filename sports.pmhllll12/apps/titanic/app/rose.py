import pickle
from pathlib import Path

import pandas as pd


_DATA_DIR = Path(__file__).resolve().parent
_CSV_PATH = _DATA_DIR / "Titanic-Dataset.csv"
_MODEL_PATH = _DATA_DIR / "titanic_decision_tree.pkl"


class Rose:
    def __init__(self):
        pass

    def save_decision_tree_model(self):
        from sklearn.model_selection import train_test_split
        from sklearn.tree import DecisionTreeClassifier

        df = pd.read_csv(_CSV_PATH)

        # 타깃/특징 분리
        y = df["Survived"]
        X = df.drop(columns=["Survived"])

        # 숫자형으로 학습 가능하도록 기본 전처리
        X = pd.get_dummies(X, dummy_na=True)
        X = X.fillna(0)

        X_train, _, y_train, _ = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y,
        )

        model = DecisionTreeClassifier(random_state=42)
        model.fit(X_train, y_train)

        with open(_MODEL_PATH, "wb") as f:
            pickle.dump(model, f)

        return {"model_path": str(_MODEL_PATH), "train_rows": len(X_train)}

    def has_decision_tree_model(self):
        return _MODEL_PATH.exists()