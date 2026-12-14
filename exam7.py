from fastapi import FastAPI, Request
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

templates = Jinja2Templates(directory='templates')

app = FastAPI()

app.mount('/static', StaticFiles(directory='static'), name='static')

@app.get('/html1')
def html1(request: Request):
    return templates.TemplateResponse(
        request=request,
        name='exam7_1.html',
        context={}
    )

@app.get('/html2')
def html2(request: Request):
    return templates.TemplateResponse(
        request=request,
        name='exam7_2.html'
    )