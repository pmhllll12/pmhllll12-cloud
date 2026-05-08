import pandas as pd
from pathlib import Path


_DATA_DIR = Path(__file__).resolve().parent
_CSV_PATH = _DATA_DIR / "Titanic-Dataset.csv"

class Walter:
    def __init__(self):
        pass

    def get_data(self):
        df = pd.read_csv(_CSV_PATH)
        # 인덱스 1번 행만 반환 (DataFrame 형태 유지)
        return df.iloc[[0]].astype(object).where(df.iloc[[0]].notna(), None)

    def get_count(self):
        df = pd.read_csv(_CSV_PATH)
        # 전체 승객 수(총 행 수) 반환
        return len(df)

    def get_survived(self):
        df = pd.read_csv(_CSV_PATH)
        # Survived 값이 1인 승객 수 반환
        return int((df["Survived"] == 1).sum())
            
    def get_dead(self):
        df = pd.read_csv(_CSV_PATH)
        # Survived 값이 0인(사망한) 승객 수 반환
        return int((df["Survived"] == 0).sum())
