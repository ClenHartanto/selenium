# Selenium Train Project 

## Run

From PowerShell, execute:

    .\run.bat

The runner installs requirements and starts main.py. Hockey scraping settings are in config\web_config.json; hockey PDF settings are in config\pdf_config.json. Tacoma staff scraping settings are in config\web_staff_config.json. Outputs are written under output\json and output\pdf. The source form is in template\team_stats_form_template.pdf.

To generate staff directory forms from the Tacoma JSON, run: python src\fill_staff_template.py. The individual PDFs are written to output\pdf\tacoma_staff.


Staff PDF paths, layout, and styling are configured in config\staff_pdf_config.json.


University of Lorraine scraper settings are in config\lorraine_config.json.


To create one simple form per Lorraine member, run: python src\fill_lorraine_template.py. PDFs are written to output\pdf\lorraine_members.


Lorraine member PDF paths, layout, and naming are configured in config\lorraine_pdf_config.json.


Profile PDF paths, field mappings, layout detection, styling, and naming are configured in config\profile_pdf_config.json.

