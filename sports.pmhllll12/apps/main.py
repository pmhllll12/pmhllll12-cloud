from fastapi import FastAPI

from titanic.app.james import James
from doro.app.doro_director import DoroDirector

app = FastAPI(title="pmhllll12 Main Page")

@app.get("/")
def read_root():
    return {"message": "FAST API 메인 페이지", "docs": "/docs"}

@app.get("/titanic/data")
def read_titanic_data():
    james = James()
    df = james.get_data()
    return df.to_dict(orient="records")

@app.get("/titanic/count")
@app.get("/titanic/data/count")
def read_titanic_count():
    james = James()
    count = james.get_count()
    return {"count": count}

@app.get("/titanic/tree")
@app.get("/titanic/data/count")
def read_titanic_tree():
    james = James()
    tree = james.has_decision_tree_model()
    return {"tree": tree}


@app.get("/titanic/data/count/survived")
def read_titanic_survived():
    james = James()
    count = james.get_survived()
    return {"survived": count}

@app.get("/titanic/data/count/dead")
def read_titanic_dead():
    james = James()
    count = james.get_dead()
    return {"dead": count}




@app.get("/doro/data")
def read_doro_data():
    doro_director = DoroDirector()
    df = doro_director.get_data()
    return df.to_dict(orient="records")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

