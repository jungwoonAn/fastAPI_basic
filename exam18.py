import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, UploadFile
from starlette.responses import HTMLResponse


@asynccontextmanager
async def my_lifespan(app:FastAPI):
    print('--Server Start--')
    if not os.path.isdir('static/files'):
        os.mkdir('static/files')  # 폴더 생성
    yield
    print('--Server End--')

app = FastAPI(lifespan=my_lifespan)

UPLOAD_DIR = "static/files"

async def save_file(file: UploadFile) -> dict:
    # 파일 이름에 섞인 경로(../ 등)를 떼어 내고 이름만 쓴다.
    filename = os.path.basename(file.filename.replace("\\", "/"))
    path = f"{UPLOAD_DIR}/{filename}"
    content = await file.read()
    with open(path, "wb") as f:
        f.write(content)
    return {"filename": filename, "content": file.content_type, "path": path}

@app.post("/singleuploadfile")
async def create_upload_file(file: UploadFile):
    return await save_file(file)

@app.post("/multiuploadfiles")
async def create_upload_files(files: list[UploadFile]):
    return [await save_file(file) for file in files]

@app.get("/")
def main():
    content="""
    <body>
        <h2>파일 업로드하여 서버에 저장하기</h2>
        <hr>
        <form action="/singleuploadfile" enctype="multipart/form-data" method="post">
            <input name="file" type="file">
            <input type="submit" value="싱글파일 업로드">
        </form>
        <hr>
        <form action="/multiuploadfiles" enctype="multipart/form-data" method="post">
            <input name="files" type="file" multiple>
            <input type="submit" value="다중파일 업로드">
        </form>
    </body>
    """
    return HTMLResponse(content=content)
