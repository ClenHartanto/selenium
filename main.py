"""Run the hockey scraper and generate per-team-season PDFs."""
from src.fill_template import main as generate_pdfs
from src.scraper import main as scrape_teams
from src.fill_staff_template import main as generate_staff_pdfs
from src.tacoma_staff_scraper import main as scrape_staff
from src.fill_lorraine_template import main as generate_lorraine_pdfs
from src.univ_lorraine_members_scraper import main as scrape_lorraine_members


def main():
    # scrape_teams()
    # generate_pdfs()
    # scrape_staff()
    # generate_staff_pdfs()
    scrape_lorraine_members()
    generate_lorraine_pdfs()


if __name__ == "__main__":
    main()
