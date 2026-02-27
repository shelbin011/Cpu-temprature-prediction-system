CPU Temperature Prediction Web App

Quick start

1. Create a virtual environment and activate it (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
python app.py
```

Open http://localhost:5000 in your browser.

Deployment

- This is a simple Flask app; you can deploy to Render, Railway, or other hosts that support Python/Flask. Ensure the host uses `python app.py` or `gunicorn app:app` to start.
