# Hockey Scraper Automation

Python Selenium workflows for hockey teams, Tacoma staff, University of Lorraine members, and synthetic profiles. Workflows collect or generate JSON, then create PDFs from configured templates.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
Copy-Item .env.example .env
```

## Run

Run `python -m my_automation.cli` or `hockey-scraper` to choose a workflow. On Windows, `run.bat` is also available. Chrome must be installed for Selenium scraping.

Workflow code is under `src/my_automation/tasks/`. Per-workflow options are under `config/`; templates are in `template/`; generated files go under `data/output/`.
