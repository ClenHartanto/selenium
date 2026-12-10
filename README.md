# Hockey Automation Workspace

### Important/ How To
run **build_automation.bat**: build ***ONLY*** automation project. you still need to run frontend manually if you want to run option 4

run **run.bat**: to run frontend project and automation project locally at the same time

___________________________________________________________________________

This repository contains two separate projects:

- [`automation/`](automation/README.md): Python Selenium scraping and PDF generation workflows.
- [`frontend/`](frontend/README.md): React + Vite Profiles Dashboard, currently independent of the automation project.

## Frontend

React + Vite implementation of the prototype in the repository PRD. It has a client-side demo login and reads the bundled synthetic profiles from `public/profiles.json`. This is not production authentication; do not use it to protect real data.

```sh
cd frontend
npm install
npm run dev
```

Demo credentials: `admin` / `admin123`. Use `npm run build` to create a production bundle.


## Automation

See [automation setup and workflow instructions](automation/README.md).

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
