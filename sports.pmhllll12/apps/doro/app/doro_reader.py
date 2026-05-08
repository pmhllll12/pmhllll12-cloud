import pandas as pd
from pathlib import Path


_DATA_DIR = Path(__file__).resolve().parent
_CSV_PATH = _DATA_DIR / "한국도로공사_교통사고통계_20241231.csv"

class DoroReader:
    def __init__(self):
        pass

    def get_data(self):
        # 공공데이터 CSV는 cp949/euc-kr인 경우가 많아서 인코딩을 순차 시도한다.
        encodings = ("utf-8-sig", "cp949", "euc-kr")
        last_error = None
        for encoding in encodings:
            try:
                df = pd.read_csv(_CSV_PATH, encoding=encoding)
                break
            except UnicodeDecodeError as exc:
                last_error = exc
        else:
            raise ValueError(
                f"지원 인코딩으로 CSV를 읽지 못했습니다: {last_error}"
            ) from last_error

        # 인덱스 1번 행만 반환 (DataFrame 형태 유지)
        return df.iloc[[1]].astype(object).where(df.iloc[[1]].notna(), None)
            
