from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()

memos = [f"メモ{i}" for i in range(30)]


@app.get("/memos/{memo_id}")
def read_memo(memo_id: Annotated[int, Path(ge=0, lt=30)]):
    return {"id": memo_id, "memo": memos[memo_id]}


@app.get("/memos")
def list_memos(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=10)] = 5,
):
    return {"items": memos[skip : skip + limit]}

