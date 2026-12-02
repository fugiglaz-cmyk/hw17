# Task 3 — REST API

Install: `pip install -r requirements.txt`; run the application with `uvicorn app.main:app --reload`; tests with `pytest -v`. TestClient fixtures replace the database path with a temporary file. Coverage: `pytest --cov=app --cov-report=term-missing`.

Note: The API schema validates name/email lengths and age range. Email syntax is intentionally simple in this learning version.
