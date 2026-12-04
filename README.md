# Selenium Train Project 

## Run

From PowerShell, execute:

    .\run.bat

The runner installs requirements and starts main.py. Scraping settings are in config\web_config.json; PDF settings are in config\pdf_config.json. The workflow writes JSON to output\json and one team-season PDF per record to output\pdf. The source template is in template\team_stats_form_template.pdf.

The Selenium and PDF code is organized under src.
