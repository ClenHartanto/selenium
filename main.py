"""Run the hockey scraper and generate per-team-season PDFs."""
from src.fill_template import main as generate_pdfs
from src.scraper import main as scrape_teams


def main():
    scrape_teams()
    generate_pdfs()


if __name__ == "__main__":
    main()
