"""Run the hockey scraper and generate per-team-season PDFs."""
from src.fill_template import main as generate_pdfs
from src.scraper import main as scrape_teams
from src.fill_staff_template import main as generate_staff_pdfs
from src.tacoma_staff_scraper import main as scrape_staff


def main():
    # scrape_teams()
    # generate_pdfs()
    scrape_staff()
    generate_staff_pdfs()


if __name__ == "__main__":
    main()
