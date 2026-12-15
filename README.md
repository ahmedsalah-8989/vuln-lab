# Vuln Lab, intentionally vulnerable training app

A local-only Flask lab with deliberate SQL injection, reflected XSS, and missing object authorization. **Do not deploy to a public or production network.** It binds to loopback and uses fictional records.

## Run locally

`python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && python app.py`

Open `http://127.0.0.1:5000`. Delete `lab.db` to reset. `PENTEST_REPORT.md` documents scope, reproduction, impact, remediation and retests. Run tests with `python -m unittest discover -s tests -v`.
