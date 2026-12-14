from typing import Annotated

from fastapi import FastAPI, HTTPException
from fastapi.params import Path

app = FastAPI()

items = {'dooly': '귀여운 아기 공룡'}

@app.get('/items/{item_id}')
def read_item(item_id: str):
    if item_id not in items:
        raise HTTPException(status_code=404, detail='{item_id} 명의 아이템은 존재하지 않습니다.')
    return {'item': items[item_id]}

@app.get('/items2/{item_id}')
def read_items2(item_id: Annotated[int, Path(title='The ID of the itme to get', ge=1)], q: str="a"):
    result = {'item_id': item_id}
    if q:
        result.update({'q': q})
    return result
