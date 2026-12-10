# Product Requirements Document (PRD)

## Selenium Profile Scraper (Python)

| | |
|---|---|
| **Version** | 0.1 (Draft) |
| **Date** | 2026-12-10 |
| **Status** | Draft for development |
| **Target app** | Profiles Dashboard web app at `http://localhost:5173/` |
| **Related doc** | `PRD.md` (Profiles Dashboard Web App) |

---

## 1. Overview

A Python script that uses **Selenium** to automate a browser, log in to the Profiles Dashboard (if needed), open the detail modal of every profile in the table across all pages, scrape the details, and save everything into a single JSON file.

## 2. Goals

- Automatically collect the full details of every profile shown in the dashboard table, including the fields that are not visible as table columns and only appear in the detail modal.
- Handle pagination automatically, from the first page until the "next page" button is disabled.
- Produce a clean JSON output file.

## 3. Non-Goals (Out of Scope for v0.1)

- Scraping any site other than the Profiles Dashboard.
- Parallel or multi-browser scraping.
- Editing, deleting, or creating data in the app.
- Scheduling or running as a service.
- Bypassing authentication other than logging in with the provided credentials.

## 4. Requirements Summary (From Stakeholder)

| # | Requirement |
|---|---|
| 1 | Open `http://localhost:5173/`. If the page is not logged in, log in with user `admin` and password `admin123`. |
| 2 | After a successful login, find the profiles table, locate and click the **arrow-up-right-from-square** icon on a row, scrape the profile details, and close the modal. |
| 3 | Repeat step 2 for every other row in the table. |
| 4 | If the **next page** button is enabled, go to the next page and repeat steps 2 and 3. |
| 5 | If the **next page** button is disabled, stop scraping. |
| 6 | Write the output to a JSON file. |

## 5. Preconditions

- The Profiles Dashboard web app is running locally at `http://localhost:5173/`.
- Python 3.10+ and a supported browser (Chrome recommended) are installed.
- The dashboard UI provides: a login page, a profiles table with a detail icon per row (arrow-up-right-from-square), a detail modal with a close control, and next/previous page buttons (this requires pagination to be implemented in the app; see Section 13).

## 6. Process Flow

```
[Start]
   |
   v
[Open http://localhost:5173/]
   |
   v
<On login page?> --yes--> [Enter admin / admin123, submit] --> <Login OK?> --no--> [Log error, exit with code 1]
   | no                                                            | yes
   v                                                               v
[Dashboard with profiles table] <--------------------------------- +
   |
   v
+--> [For each row on the current page]
|        |
|        v
|    [Click arrow-up-right-from-square icon]
|        |
|        v
|    [Wait for modal, scrape details]
|        |
|        v
|    [Close modal, wait until it is gone]
|        |
|        v
|    [Store record in memory]
|        |
+--------+ (next row)
   |
   v (all rows on page done)
<Next page button enabled?>
   | yes                         | no
   v                             v
[Click next page,           [Stop scraping]
 wait for table refresh]          |
   |                              v
   +---> (back to row loop)  [Write JSON output] --> [Close browser] --> [End]
```

## 7. Functional Requirements

### 7.1 Browser Setup

| ID | Requirement | Priority |
|---|---|---|
| FR-1 | Launch Chrome through Selenium WebDriver (Selenium 4.6+ manages the driver automatically via Selenium Manager). | Must |
| FR-2 | Support a `--headless` option; default is visible (non-headless) mode for easier debugging. | Should |
| FR-3 | Always close the browser at the end, including when an error occurs (`try/finally`). | Must |

### 7.2 Navigation and Login

| ID | Requirement | Priority |
|---|---|---|
| FR-4 | Open `http://localhost:5173/` (base URL configurable). | Must |
| FR-5 | Detect whether the user is on the login page (for example, by checking for the username/password inputs, or the URL containing `/login`). | Must |
| FR-6 | If on the login page, enter username `admin` and password `admin123`, then click the Login button. | Must |
| FR-7 | Treat login as successful when the dashboard page loads and the profiles table is present. | Must |
| FR-8 | If login fails (error message shown or table never appears within the timeout), log the error and exit with a non-zero exit code. | Must |
| FR-9 | If the app is already logged in (the dashboard shows directly), skip the login step. | Must |

### 7.3 Table and Modal Scraping

| ID | Requirement | Priority |
|---|---|---|
| FR-10 | Locate the profiles table and its rows on the current page. | Must |
| FR-11 | For each row, find and click the **arrow-up-right-from-square** icon/button in that row. | Must |
| FR-12 | Wait explicitly until the detail modal is visible before reading it. | Must |
| FR-13 | Scrape all profile details shown in the modal (see Section 8 for the data model). | Must |
| FR-14 | Close the modal (close button, or `Esc` key as fallback) and wait until it is no longer visible before moving to the next row. | Must |
| FR-15 | Repeat for every row on the page, in order. | Must |
| FR-16 | Re-locate row elements on each iteration (by index) to avoid `StaleElementReferenceException` after the DOM updates. | Must |
| FR-17 | If a single row fails (modal does not open, element not found), retry up to N times (default 2), then log the failure, skip the row, and continue. | Should |

### 7.4 Pagination

| ID | Requirement | Priority |
|---|---|---|
| FR-18 | After finishing all rows on a page, check the **next page** button. | Must |
| FR-19 | If the button is **enabled**, click it, wait for the table content to change (for example, the first row's text differs from the previous page, or a page indicator updates), then repeat FR-10 to FR-17. | Must |
| FR-20 | If the button is **disabled** (disabled attribute, `aria-disabled="true"`, or a disabled CSS class), stop scraping. | Must |
| FR-21 | Add a safety limit on pages (default 100) to prevent an infinite loop if the button never becomes disabled. | Should |

### 7.5 Output

| ID | Requirement | Priority |
|---|---|---|
| FR-22 | Save all scraped records into one JSON file (default `output/scraped_profiles.json`, path configurable). | Must |
| FR-23 | Create the output folder if it does not exist. | Must |
| FR-24 | Write the file with UTF-8 encoding and indentation (`indent=2`, `ensure_ascii=False`). | Must |
| FR-25 | If an error stops the run midway, still write the records collected so far (partial output) and mark the failure in the logs. | Should |
| FR-26 | Do not create duplicate records: skip a profile if an identical record (same email) was already scraped. | Should |

### 7.6 Logging and Run Summary

| ID | Requirement | Priority |
|---|---|---|
| FR-27 | Log progress with timestamps (for example, "Page 2, row 4/10: scraped Avery Smith"). | Must |
| FR-28 | At the end, print a summary: pages visited, records scraped, rows skipped or failed, duration, and the output path. | Should |
| FR-29 | Save a screenshot to `logs/` when an unrecoverable error happens. | Could |

## 8. Data Model (Output)

The output is a JSON **array of profile objects**. To make the result easy to compare with the original `synthetic_profiles.json`, it should use the **same nested structure and key names** as the source data:

```json
[
  {
    "personal_details": {
      "first_name": "Alex",
      "last_name": "Collins",
      "date_of_birth": "1969-02-21",
      "gender": "Male",
      "nationality": "American"
    },
    "contact_information": {
      "email": "alex.collins.01@example.invalid",
      "phone": "+1-202-555-0101",
      "street_address": "101 Example Street",
      "city": "Madison",
      "postal_code": "00001",
      "country": "United States"
    },
    "emergency_contact": {
      "name": "Harper Hall",
      "relationship": "Friend",
      "phone": "+1-202-555-0126"
    },
    "current_position": {
      "job_title": "Project Coordinator",
      "department": "Administration",
      "employer_organization": "Example Organization",
      "work_email": "alex.collins.01.work@example.invalid",
      "start_date": "2024-03-20"
    },
    "education": {
      "highest_degree": "Bachelor's degree",
      "field_of_study": "Public Health",
      "institution": "North Valley College",
      "year_completed": "1994"
    },
    "skills_experience": "Technical support, troubleshooting, and training",
    "notes": "Synthetic test record; not a real person.",
    "date": "2026-12-10"
  }
]
```

- All values are strings, scraped as displayed in the modal.
- Missing or empty fields are saved as an empty string `""` (not omitted), so every record has the same shape.
- The mapping from modal labels to JSON keys is defined in the script as a single dictionary, so it is easy to update if the UI labels change.

## 9. Non-Functional Requirements

| Area | Requirement |
|---|---|
| **Reliability** | Use **explicit waits** (`WebDriverWait` with `expected_conditions`); avoid fixed `time.sleep()` except for optional short delays. Default timeout: 10 seconds, configurable. |
| **Robustness** | Handle `TimeoutException`, `NoSuchElementException`, `StaleElementReferenceException`, and `ElementClickInterceptedException` (retry or scroll into view). |
| **Maintainability** | Keep all selectors in one place (constants or a config section) and separate the code into small functions (`login`, `scrape_current_page`, `scrape_modal`, `go_next_page`, `save_json`). |
| **Configurability** | Base URL, credentials, output path, headless mode, timeout, and max pages configurable through CLI arguments or environment variables, with the defaults from this document. |
| **Performance** | Target the full run of 25 profiles in under 2 minutes in normal conditions. |
| **Compatibility** | Python 3.10+, Selenium 4.x, Chrome (latest stable). Works on Windows, macOS, and Linux. |

## 10. Technical Notes

### 10.1 Suggested Project Structure

```
selenium_scraper/
├── scraper.py              # main script (or src/ layout for larger version)
├── requirements.txt        # selenium
├── .env.example            # BASE_URL, APP_USERNAME, APP_PASSWORD (optional)
├── output/
│   └── scraped_profiles.json
└── logs/
```

### 10.2 Selector Strategy

The exact HTML of the app is not defined in this PRD, so the selectors must be confirmed against the real page. Recommended order of preference:

1. `data-testid` or other stable attributes (ask the web app to add these, for example `data-testid="view-profile-btn"`).
2. `aria-label` / `title` attributes on the icon button.
3. Stable CSS classes or the icon's class name (for example, `fa-arrow-up-right-from-square` if Font Awesome, or the SVG's class/name if using an icon library).
4. XPath based on structure, as a last resort.

Avoid selectors based on position or auto-generated class names, since they break when the UI is rebuilt.

### 10.3 Key Implementation Notes

- **Stale elements:** After closing a modal or changing the page, previously found elements may become stale. Re-query rows by index each time (`rows = driver.find_elements(...)`, then `rows[i]`).
- **Modal close:** Wait for the modal (or its overlay) to become invisible before clicking the next row; otherwise the overlay can intercept the click.
- **Page change detection:** After clicking next, wait until the first row's text changes (or the page number indicator updates) rather than sleeping for a fixed time.
- **Disabled detection:** Check `element.is_enabled()` together with the `aria-disabled` attribute and the CSS class, since different UI libraries mark disabled buttons differently.
- **Login detection:** Check for the presence of the password input instead of relying only on the URL.

### 10.4 Basic CLI (Suggested)

```
python scraper.py --url http://localhost:5173/ --output output/scraped_profiles.json --headless --timeout 10
```

## 11. Error Handling

| Situation | Expected behavior |
|---|---|
| App not running / URL unreachable | Log a clear message ("Cannot reach http://localhost:5173/"), exit code 1. |
| Login fails | Log the error, exit code 1, no output file. |
| Profiles table not found | Log the error, save a screenshot, exit code 1. |
| Modal does not open for a row | Retry, then skip the row and record it in the failed list. |
| Next page button not found | Treat it as the last page and stop (log a warning). |
| Unexpected exception mid-run | Save partial results, log the traceback, exit with a non-zero code. |
| Output path not writable | Log the error and exit with a non-zero code. |

## 12. Acceptance Criteria

1. **Login:** When started on the login page, the script logs in with `admin` / `admin123` and reaches the dashboard. When already logged in, it skips login.
2. **Modal scraping:** For each row, the script opens the detail modal through the arrow-up-right-from-square icon, scrapes the details, and closes the modal before moving on.
3. **All rows:** Every row on the current page is processed.
4. **Pagination:** The script goes to the next page while the next button is enabled and stops when it is disabled.
5. **Completeness:** Running against the full dataset produces **25 records** (matching `synthetic_profiles.json`) with no duplicates.
6. **Data accuracy:** The scraped JSON matches the contents of `synthetic_profiles.json` field by field (apart from record order, if the table is sorted differently).
7. **Output:** A valid, UTF-8, indented JSON file exists at the configured path and has the structure in Section 8.
8. **Failure handling:** A failure on one row does not stop the run; the row is logged and the script continues. The final summary lists any skipped rows.
9. **Cleanup:** The browser is closed at the end of every run, including failed runs.

## 13. Dependencies and Assumptions

- The web app implements **pagination** with next/previous buttons. The current Profiles Dashboard PRD lists pagination only as optional (FR-18, "Could"), and a row detail modal as optional (FR-19). **Both must be implemented in the app for this scraper to work.**
- The app's detail modal shows all the profile fields listed in Section 8.
- The credentials `admin` / `admin123` remain valid.
- The page size and the total number of records may change; the script must not hardcode them.

## 14. Open Questions

1. What are the exact selectors (or `data-testid` values) for the login inputs, login button, table, row icon, modal, close button, and next-page button?
2. Does the modal show every field, or are some fields only visible in the table?
3. How should the output be handled if the file already exists: overwrite, or add a timestamp to the filename?
4. Should the script run headless by default, or visible?
5. Should the credentials stay hardcoded in the script, or be read from environment variables only?
6. Is `Esc` a valid way to close the modal, or only the close button?

## 15. Future Enhancements (Backlog)

- Export to CSV in addition to JSON.
- Resume from the last scraped page after a failure.
- Automatic comparison against `synthetic_profiles.json` to report mismatches.
- Migration to Playwright for faster and more stable runs.
- Run in CI as a smoke test of the dashboard.

## 16. Milestones (Suggested)

| Milestone | Scope |
|---|---|
| M1 | Project setup, browser launch, open URL, login detection and login |
| M2 | Table row loop, open and close the modal, scrape one profile |
| M3 | Scrape all rows on a page, map the fields to the JSON structure |
| M4 | Pagination loop with the stop condition |
| M5 | JSON output, logging, run summary, error handling and retries |
| M6 | Validate against `synthetic_profiles.json` and finalize |
