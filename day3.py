from fastapi import FastAPI

app = FastAPI()

stations = ["こんにちは", "Codex", "PR作成よろしく", "Slackのボット", "RAG"]

# http://127.0.0.1:8000/stations?skip=2&limit=3&q=R
# 前提：引数はURLの?以降から来る
# パスに{}がない引数をFastAPIはクエリパラメータとして扱う。
# クエリパラメータってなに？

@app.get("/stations")
# skipってなに？先頭から何個飛ばすか0なので飛ばしていない こんにちはが飛んでいる。
# limitってなに？最大何個返すかlimit=2なので2個返す
# qってなに？この文字を含むものだけに絞るって意味記載していたら絞るけどなければNoneで絞らない。
def list_stations(skip: int = 1, limit: int = 2, q: str | None = None):
    items = stations
    if q:
    # もし、stationの中にqが含まれていたら
    # itemsを展開してstationにする？っていいのかな？
        items = [station for station in items if q in station] # ここがわからないかな。sは変数かな？
    # なんでこの書き方なのかわからないかな
    # 
    return {"items": items[skip : skip + limit]} 


