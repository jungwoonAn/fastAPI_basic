# FastAPI Basic

파이썬 입문자를 위한 FastAPI 학습 교안과 예제 코드다. 예제를 순서대로 실행하면서 요청을 받고, 검증하고, 응답하는 방법을 익힌다.

- 교안 PDF: [docs/fastAPI_basic_학습교안.pdf](docs/fastAPI_basic_학습교안.pdf)
- 과정 소개: [docs/intro.md](docs/intro.md)

## 폴더 구성

```
fastAPI_basic
├─ README.md
├─ docs
│  ├─ intro.md                  과정 소개(PDF 첫 장)
│  ├─ theory/                   이론편
│  ├─ lessons/                  1~10교시, 부록, 연습문제 정답
│  ├─ images/                   교안에 넣는 화면
│  ├─ 원본대비_수정사항.md      강사용(PDF 에 포함하지 않음)
│  └─ fastAPI_basic_학습교안.pdf
├─ fastapi_edu                  예제 코드
│  ├─ main.py, exam1.py ~ exam18.py
│  ├─ templates/
│  ├─ static/
│  └─ requirements.txt
└─ tools
   └─ build_pdf.py              PDF 빌더
```

## 예제 실행

Python 3.10 이상이 필요하며 3.12 이상을 권장한다. `fastapi_edu` 폴더를 `D:\fastapi\fastapi_edu` 에 복사한 뒤 실행한다.

```
cd /d D:\fastapi\fastapi_edu
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

위 명령은 명령 프롬프트(cmd) 기준이다. PowerShell 에서는 첫 줄을 `cd D:\fastapi\fastapi_edu` 로 바꾼다. macOS, Linux 에서는 `source .venv/bin/activate` 로 활성화한다.

브라우저에서 http://127.0.0.1:8000 에 접속한다. API 문서는 http://127.0.0.1:8000/docs 에서 확인한다.

## 예제 목록

| 파일 | 실행 명령 | 내용 |
|---|---|---|
| main.py | `uvicorn main:app --reload` | 첫 서버 |
| exam1, exam2 | `uvicorn exam1:app --reload` | 요청 처리, 반환값 |
| exam3, exam4 | `uvicorn exam3:app --reload` | 경로 매개변수, 열거형 |
| exam5 | `uvicorn exam5:app2 --reload` | 쿼리 매개변수 (객체 이름이 `app2`) |
| exam6 | `uvicorn exam6:app --reload` | 필수와 선택, 정적 파일 |
| exam7, exam8 | `uvicorn exam7:app --reload` | Jinja2 템플릿 |
| exam9 ~ exam11 | `uvicorn exam9:app --reload` | 요청 바디, Pydantic |
| exam12, exam13 | `uvicorn exam12:app --reload` | 입력 검증, 예외 처리 |
| exam14 | `uvicorn exam14:app --reload` | 응답 모델 |
| exam15 ~ exam17 | `uvicorn exam15:app --reload` | 폼 데이터, 파일 업로드 |
| exam18 | `uvicorn exam18:app --reload` | 업로드 파일 저장 |

여러 파일이 묶인 줄은 파일 이름의 번호만 바꿔 실행한다.


## 참고
- 실행 결과는 Python 3.13, FastAPI 0.168, Pydantic 2.14 (Linux) 에서 확인했다.
- `static/images` 의 그림은 글자만 있는 연습용이다.
- exam18 의 파일 저장 코드는 학습용이다. 실제 서비스에 쓰려면 10교시의 주의 사항을 적용한다.
