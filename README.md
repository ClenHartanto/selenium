# Hockey Scraper

Selenium workflows for hockey teams, Tacoma staff, University of Lorraine members, and synthetic profiles. The workflows scrape or generate JSON, then create PDFs from configured templates.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
Copy-Item .env.example .env
```

## Run

Run `python -m my_automation.cli` or `hockey-scraper` to choose a workflow. On Windows, `run.bat` is also available. Chrome must be installed for Selenium scraping.

Workflow modules are under `src/my_automation/tasks/`. Scraping and PDF options are in the JSON files under `config/`; shared paths are in `config/settings.yaml`. Templates are in `template/`. Generated files go under `data/output/`.
