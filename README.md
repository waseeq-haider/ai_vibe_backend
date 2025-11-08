# Flask Backend API

A simple Flask API for submitting user data to a CSV file.

## Endpoints

### GET /api/health
Returns health status.
```json
{"ok": true}
```

### POST /api/submit
Accepts JSON with `name`, `age`, and `email`. Validates input and appends to CSV.

**Request:**
```json
{
  "name": "Ada",
  "age": 30,
  "email": "ada@lovable.dev"
}
```

**Response:**
```json
{
  "ok": true,
  "message": "Saved",
  "id": "uuid-here"
}
```

## Setup

1. Create virtual environment:
```bash
python -m venv .venv
```

2. Activate virtual environment:
- Windows: `.venv\Scripts\activate`
- Linux/Mac: `source .venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the app:
```bash
python app.py
```

## Testing

Test health endpoint:
```bash
curl http://127.0.0.1:5000/api/health
```

Test submit endpoint:
```bash
curl -X POST http://127.0.0.1:5000/api/submit -H "Content-Type: application/json" -d '{"name":"Ada","age":30,"email":"ada@lovable.dev"}'
```

## CORS

The API allows requests from:
- `http://localhost:5173`
- `http://localhost:5500`
- `https://YOUR-PAGES-SUBDOMAIN.pages.dev` (update with your actual domain)

## Data Storage

Submissions are saved to `~/data/submissions.csv` with the following fields:
- `id`: Unique UUID
- `name`: User name
- `age`: User age (optional)
- `email`: User email
- `timestamp`: ISO timestamp
- `ip`: Client IP address

