from typing import Annotated

from fastapi import FastAPI, File, UploadFile
from starlette.responses import HTMLResponse

app = FastAPI()

@app.post('/singlefile')
def create_file(file: Annotated[bytes, File()]):
    return {'file_size': len(file)}

@app.post('/singleuploadfile')
def create_upload(file: UploadFile):
    return {'filename': file.filename}

@app.get("/")
def main():
    content="""
    <body>
        <h2>단일 파일 업로드</h2>
        <hr>
        <form action="/singlefile" enctype="multipart/form-data" method="post">
            <input name="file" type="file">
            <input type="submit">
        </form>
        <hr>
        <form action="/singleuploadfile" enctype="multipart/form-data" method="post">
            <input name="file" type="file">
            <input type="submit">
        </form>
    </body>
    """
    return HTMLResponse(content=content)
