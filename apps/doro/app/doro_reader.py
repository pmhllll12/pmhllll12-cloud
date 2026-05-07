import pandas as pd

_DATA_DIR = Path(__file__).resolve().parent
_CSV_PATH = _DATA_DIR / "한국도로공사_교통사고통계_20241231.csv"

class Reader:
    def __init__(self):
        pass

    def get_data(self):
        df = pd.read_csv("한국도로공사_교통사고통계_20241231.csv", encoding="cp949")
        print(df.head(10))
    
@app.get("/한국도로공사_교통사고통계_20241231.csv/data")
def read_한국도로공사_교통사고통계_20241231.csv_data():
    james = James()
    df = james.get_data()
    return data