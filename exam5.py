from fastapi import FastAPI

app2 = FastAPI()

cat_db = [
    {'cat': '까미'},
    {'cat': '로디'},
    {'cat': '강상'},
    {'cat': '야옹'},
    {'cat': '뽀양'}
]

@app2.get('/cats')
async def read_cat(skip: int=0, limit: int=10)->list:
    return cat_db[skip:skip+limit]  # list slicing

@app2.get('/cats/{cat_id}')
def read_cat(cat_id: str, q: str|None=None)->dict:
    if q:
        return {'cat_id': cat_id, 'q': q}
    else:
        return {'cat_id': cat_id}