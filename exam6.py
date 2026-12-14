from fastapi import FastAPI
from starlette.staticfiles import StaticFiles

app = FastAPI()

# /static 폴더 마운트
app.mount("/static", StaticFiles(directory='static'), name="static")

@app.get('/items/{item_id}')
def read_item(item_id: str, q: str|None=None, short: bool=False)->dict:
    item = {'item_id': item_id}
    if q:
        item.update({'q': q})
    if not short:
        item.update({'description': '유용한 상품!!'})

    return item

@app.get('/items2/{item_id}')
def read_item2(item_id: str, needy: str)->dict:
    item = {'item_id': item_id, 'needy': needy}
    return item