from fastapi import FastAPI

app = FastAPI()

@app.get('/test1')
async def test1():
    return {"name": "둘리"}

@app.get('/test2')
def test2():
    return ["또치", "도우너", "희동이"]

@app.get('/test3')
def test3():
    return "<h1>hello, fastapi~</h1>"

@app.get('/test4')
def test4():
    return 1000