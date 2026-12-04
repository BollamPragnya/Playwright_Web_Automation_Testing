# Playwright Web Automation Testing

An AI-assisted practice project for browser-based functional testing of the public Sauce Demo e-commerce application (https://www.saucedemo.com/). No real purchases or personal credentials are used.

## Stack
Python, Playwright, Pytest, pytest-html, GitHub Actions.

## Test coverage (11 cases)
- Successful login
- Wrong password, missing username, missing password, locked account
- Product price sorting
- Add and remove cart items
- Successful checkout and required-field validation
- Logout

## Run locally
Use Python 3.10 or later. From the repository root:

```bash
python -m venv .venv
```
Activate with `.venv\Scripts\activate` on Windows PowerShell or `source .venv/bin/activate` on macOS/Linux.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```
Use `python -m pytest --headed` to watch the browser. Open `report.html` for the HTML report. Failure screenshots and traces are saved under `test-results/`. Each test uses a fresh browser context. The page object in `pages/shop.py` encapsulates shared actions.

## CI
GitHub Actions runs the suite on pushes and pull requests, and uploads reports. The public demo site must be reachable. Live browser execution has not been verified during project generation; run the suite before claiming results.

## Practice extension
Add a test for sorting prices high to low, verify the result, and document your own changes before submitting this portfolio project to an employer.
