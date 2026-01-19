# OCR buletin românesc

Aplicație web simplă care primește o poză cu un buletin românesc și extrage textul folosind Tesseract OCR.

## Rulare locală

1. Instalează Tesseract pe sistemul tău (include și limba română):

   - macOS: `brew install tesseract-lang`
   - Ubuntu: `sudo apt-get install tesseract-ocr tesseract-ocr-ron`

2. Creează un mediu virtual și instalează dependențele:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Pornește serverul:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

4. Deschide `http://localhost:8000`.
