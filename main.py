"""
벽돌깨기 게임 서버 (FastAPI)

실행 방법:
    uvicorn main:app --host 0.0.0.0 --port 8000

그러면 http://localhost:8000 에서 게임이 열립니다.
친구에게 공유하려면 ngrok 등으로 이 서버를 인터넷에 노출시키면 됩니다.
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="벽돌깨기 게임")

# static 폴더 안의 파일들을 /static 경로로 제공
STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def home():
    """루트 주소로 접속하면 게임 화면(index.html)을 보여준다."""
    return FileResponse(STATIC_DIR / "index.html")
