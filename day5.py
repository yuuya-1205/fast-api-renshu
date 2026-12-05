from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Memo(BaseModel):
    title: str
    body: str | None = None

# メモの保存場所
memos: list[Memo] = []

# メモを1件保存する
@app.post("/memos")
def create_memo(memo: Memo):
    # memosリストから生えているappendメソッドを用いている。
    memos.append(memo)
    # len()はlengthの略かな
    # memosリストにある数から1引いた数をidをする。
    return {"id": len(memos) - 1, "memo": memo}
    # idが0があるってなんか変ではないか？

# メモの一覧を返す(GET)
@app.get("/memos")
def list_memos(q: str | None = None):
    # ここがなにをしたいのかよくわからないかな。
    # リストを展開してfor文で再設定している感じはあるかな。
    items = [{"id": i, "memo": m} for i, m in enumerate(memos)]
    if q:
        items = [x for x in items if q in x["memo"].title]
    return {"items": items}
# getメソッドをリクエストすると
# itemsがレスポンスで返ってくるってこと？

# メモの一覧の1部を取得する
@app.get("/memos/{memo_id}")
def read_memo(memo_id: int):
    if memo_id < 0 or memo_id >= len(memos):
        raise HTTPException(status_code=404, detail="そのメモはありません")
    return {"id": memo_id, "memo": memos[memo_id]}
