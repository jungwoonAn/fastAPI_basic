from fastapi import FastAPI
from fastapi.params import Query

app = FastAPI()

@app.get('/items1')
def read_item1(q: str|None=None):
    results = {'items': [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({'q': q})
    return results

@app.get('/items2')
def read_item2(q: str|None=Query(default='None', min_length=5, max_length=10)):
    results = {'items': [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({'q': q})
    return results

@app.get('/items3')
def read_item3(q: str|None=Query(default='None', min_length=5, max_length=10, pattern=r'^a')):
    results = {'items': [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({'q': q})
    return results