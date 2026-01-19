from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pytesseract
from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="OCR Buletin Romania")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request, "text": None})


@app.post("/ocr", response_class=HTMLResponse)
async def ocr(
    request: Request,
    document: UploadFile = File(...),
    language: str = Form("ron"),
) -> HTMLResponse:
    image_bytes = await document.read()
    image = Image.open(BytesIO(image_bytes))
    text = pytesseract.image_to_string(image, lang=language)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "text": text, "filename": document.filename},
    )
