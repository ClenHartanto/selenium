"""Run one of the configured hockey, Tacoma, or Lorraine workflows."""
from src.hockey.fill_template import main as generate_pdfs
from src.hockey.scraper import main as scrape_teams
from src.tacoma.fill_staff_template import main as generate_staff_pdfs
from src.tacoma.tacoma_staff_scraper import main as scrape_staff
from src.lorraine.fill_lorraine_template import main as generate_lorraine_pdfs
from src.lorraine.univ_lorraine_members_scraper import main as scrape_lorraine_members
from src.profile.generate_profiles import main as generate_profiles
from src.profile.fill_profile_template import main as fill_profile_template
    


def main():
    workflows = {
        "1": ("Hockey teams", scrape_teams, generate_pdfs),
        "2": ("Tacoma staff", scrape_staff, generate_staff_pdfs),
        "3": ("Univ Lorraine", scrape_lorraine_members, generate_lorraine_pdfs),
        "4": ("Generate profiles", generate_profiles, fill_profile_template),
    }

    while True:
        print("\nChoose a workflow:")
        for key, (name, _, _) in workflows.items():
            print(f"{key}. {name}")
        print("q. Quit")
        choice = input("Selection: ").strip().lower()

        if choice == "q":
            return
        if choice not in workflows:
            print("Invalid selection. Choose 1, 2, 3, or q.")
            continue

        name, scrape, generate = workflows[choice]
        print(f"\nRunning {name}...")
        scrape()
        generate()
        print(f"Finished {name}.")


if __name__ == "__main__":
    main()
