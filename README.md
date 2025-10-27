# Playwright Automation (Python)

This repository contains a Python Playwright + pytest setup for browser automation.

## Prerequisites
- Python 3.12+ installed
- Linux system (this setup is optimized for Ubuntu/Debian)

## Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

## Install dependencies
```bash
pip install --upgrade pip setuptools wheel
pip install playwright pytest pytest-playwright
```

## Install Playwright browsers
```bash
playwright install
```

If you encounter missing system libraries on Linux, run (requires sudo):
```bash
sudo venv/bin/python -m playwright install-deps
```

## Project structure (recommended)
```
.
├── README.md
├── tests/
│   └── test_sample.py
├── pytest.ini
├── conftest.py  # optional shared fixtures
└── requirements.txt
```

## Sample test (create at tests/test_sample.py)
```python
from playwright.sync_api import Page

def test_example(page: Page):
    page.goto("https://example.com")
    assert page.title() == "Example Domain"
```

## Run tests
```bash
# From project root with venv active
pytest -v --headed  # visible browser
# or
pytest -v           # headless
```

## Tips
- Use `--browser chromium|firefox|webkit` to select a browser.
- Record selectors with `playwright codegen https://example.com`.
- Save dependencies:
```bash
pip freeze > requirements.txt
```

