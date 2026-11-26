# flask-notes-api

Minimal Flask + SQLite REST API for quick revision notes.

## Setup
```bash
pip install -r requirements.txt
python seed.py
python app.py
```

## Endpoints
- `GET /health`
- `GET /notes` (optional `?tag=` and `?q=`)
- `GET /notes/<id>`
- `POST /notes`
- `PATCH /notes/<id>`
- `DELETE /notes/<id>`
- `GET /tags`

## Tests
```bash
python -m unittest test_api.py
```
