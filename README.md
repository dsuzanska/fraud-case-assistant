# Fraud Case Assistant

A small web tool that helps a fraud analyst with case notes. It suggests a fraud
category and drafts a short report. A person always makes the final decision.

All cases are invented. There is no real customer data in this project.

**Status:** work in progress.

## Run it

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000. The API description is at http://127.0.0.1:8000/docs.

Run the tests with `pytest`.
