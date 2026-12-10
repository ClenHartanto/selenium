from datetime import date, timedelta
import json
from pathlib import Path
import random

PROJECT_ROOT = Path(__file__).resolve().parents[3]
OUTPUT_PATH = PROJECT_ROOT / "data" / "output" / "json" / "synthetic_profiles.json"

FIRST_NAMES = ["Alex", "Avery", "Blake", "Casey", "Drew", "Elliot", "Emery", "Finley", "Harper", "Jamie", "Jordan", "Kai", "Logan", "Morgan", "Parker", "Quinn", "Reese", "Riley", "Robin", "Sam", "Skyler", "Taylor", "Terry", "Cameron", "Dakota"]
LAST_NAMES = ["Adams", "Baker", "Brooks", "Campbell", "Carter", "Chen", "Collins", "Diaz", "Edwards", "Foster", "Garcia", "Green", "Hall", "Hughes", "Johnson", "Kim", "Lewis", "Martin", "Miller", "Nelson", "Patel", "Reed", "Smith", "Turner", "Wilson"]
JOB_TITLES = ["Research Analyst", "Project Coordinator", "Data Specialist", "Program Manager", "Systems Administrator"]
DEPARTMENTS = ["Research", "Operations", "Information Technology", "Community Programs", "Administration"]
DEGREES = ["Bachelor's degree", "Master's degree", "Associate degree", "Doctoral degree"]
FIELDS = ["Computer Science", "Public Health", "Business Administration", "Biology", "Information Systems"]
INSTITUTIONS = ["Example State University", "North Valley College", "Lakeside Institute", "Central Technical University"]


def random_date(rng, start, end):
    return start + timedelta(days=rng.randrange((end - start).days + 1))


def make_profile(index, rng, today):
    first = FIRST_NAMES[index - 1]
    last = rng.choice(LAST_NAMES)
    full_name = f"{first} {last}"
    email_name = f"{first}.{last}.{index:02d}".lower()
    dob = random_date(rng, date(today.year - 65, 1, 1), date(today.year - 21, 12, 31))
    start_date = random_date(rng, date(today.year - 8, 1, 1), today)
    year_completed = rng.randint(max(1980, dob.year + 18), today.year - 1)
    phone = f"+1-202-555-{100 + index:04d}"  # Fictional 555-0100 through 555-0199 range.
    return {
        "personal_details": {
            "first_name": first,
            "last_name": last,
            "date_of_birth": dob.isoformat(),
            "gender": rng.choice(["Male", "Female"]),
            "nationality": "American",
        },
        "contact_information": {
            "email": f"{email_name}@example.invalid",
            "phone": phone,
            "street_address": f"{100 + index} Example Street",
            "city": rng.choice(["Springfield", "Riverton", "Fairview", "Madison"]),
            "postal_code": f"000{index:02d}",
            "country": "United States",
        },
        "emergency_contact": {
            "name": f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
            "relationship": rng.choice(["Sibling", "Parent", "Partner", "Friend"]),
            "phone": f"+1-202-555-{125 + index:04d}",
        },
        "current_position": {
            "job_title": rng.choice(JOB_TITLES),
            "department": rng.choice(DEPARTMENTS),
            "employer_organization": "Example Organization",
            "work_email": f"{email_name}.work@example.invalid",
            "start_date": start_date.isoformat(),
        },
        "education": {
            "highest_degree": rng.choice(DEGREES),
            "field_of_study": rng.choice(FIELDS),
            "institution": rng.choice(INSTITUTIONS),
            "year_completed": str(year_completed),
        },
        "skills_experience": rng.choice([
            "Data analysis, reporting, and documentation",
            "Project coordination and stakeholder communication",
            "Technical support, troubleshooting, and training",
            "Research methods, writing, and presentation",
        ]),
        "notes": "Synthetic test record; not a real person.",
        "date": today.isoformat(),
    }


def main():
    rng = random.SystemRandom()
    today = date.today()
    profiles = [make_profile(index, rng, today) for index in range(1, 26)]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as output:
        json.dump(profiles, output, ensure_ascii=False, indent=2)
        output.write("\n")
    print(f"Generated {len(profiles)} synthetic profiles: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()


