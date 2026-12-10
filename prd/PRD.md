# Product Requirements Document (PRD)

## Profiles Dashboard Web App

| | |
|---|---|
| **Version** | 0.1 (Draft) |
| **Date** | 2026-12-10 |
| **Status** | Draft for development |
| **Data source** | `synthetic_profiles.json` (25 synthetic records) |

---

## 1. Overview

A simple web application with two pages: a **Login page** and a **Dashboard page**. After a successful login, the user is redirected to the dashboard, which displays the contents of `synthetic_profiles.json` in a table.

This is an initial version (MVP / prototype). Authentication uses hardcoded credentials and the data comes from a static JSON file. Both are expected to be replaced later.

## 2. Goals

- Provide a login gate in front of the dashboard.
- Redirect the user to the dashboard after successful login.
- Display all profile records from `synthetic_profiles.json` in a readable table.

## 3. Non-Goals (Out of Scope for v0.1)

- User registration, password reset, or "remember me".
- Multiple users, roles, or permissions.
- Real database or backend API for profile data.
- Creating, editing, or deleting profile records.
- Production-grade security (see Section 9).

## 4. Target User

| User | Description |
|---|---|
| Admin | A single user who logs in with the predefined credentials and views the profiles table. |

## 5. User Flow

```
[Open app] --> [Login page]
                   |
          enter username + password
                   |
         +---------+----------+
         | valid              | invalid
         v                    v
   [Dashboard page]    [Show error message,
         |              stay on Login page]
      [Logout]
         |
         v
   [Login page]
```

- If an unauthenticated user opens `/dashboard` directly, they are redirected to `/login`.
- If an authenticated user opens `/login`, they are redirected to `/dashboard`.

## 6. Functional Requirements

### 6.1 Login Page (`/login`)

| ID | Requirement | Priority |
|---|---|---|
| FR-1 | The page has a **username** field, a **password** field (masked), and a **Login** button. | Must |
| FR-2 | For now, the only valid credentials are: username `admin`, password `admin123`. | Must |
| FR-3 | On valid credentials, the user is redirected to `/dashboard`. | Must |
| FR-4 | On invalid credentials, show a clear error message (e.g. "Invalid username or password") and keep the user on the login page. | Must |
| FR-5 | Empty fields show a validation message and the form is not submitted. | Must |
| FR-6 | Pressing **Enter** in either field submits the form. | Should |
| FR-7 | The password field has no show/hide toggle in v0.1 (optional enhancement). | Could |

### 6.2 Authentication / Session

| ID | Requirement | Priority |
|---|---|---|
| FR-8 | After a successful login, the app keeps the user logged in for the browser session (e.g. session cookie or token). | Must |
| FR-9 | The dashboard is a protected route: unauthenticated access redirects to `/login`. | Must |
| FR-10 | The dashboard has a **Logout** button that ends the session and returns to `/login`. | Must |

### 6.3 Dashboard Page (`/dashboard`)

| ID | Requirement | Priority |
|---|---|---|
| FR-11 | The page shows a header with the app title and the **Logout** button. | Must |
| FR-12 | The page shows a table containing all records from `synthetic_profiles.json` (25 rows). | Must |
| FR-13 | Each record is one row; each selected field is one column (see Section 7.2). | Must |
| FR-14 | Nested JSON objects are flattened for display (e.g. `personal_details.first_name` becomes a "First Name" column). | Must |
| FR-15 | The table shows the total record count (e.g. "Showing 25 profiles"). | Should |
| FR-16 | Search/filter box that filters rows across visible columns. | Should |
| FR-17 | Clicking a column header sorts the table ascending/descending. | Should |
| FR-18 | Pagination (e.g. 10 rows per page) if the layout becomes too long. | Could |
| FR-19 | A row detail view (modal or expandable row) to show all fields, including those not shown as columns. | Could |
| FR-20 | Show an empty state ("No profiles found") if the data is empty, and an error state if the data fails to load. | Must |

## 7. Data Requirements

### 7.1 Source Data

The file `synthetic_profiles.json` is a JSON **array of 25 objects**. All records share the same schema, and every field is a string. Each record has this structure:

```json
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
```

> All records are synthetic test data (marked in the `notes` field). They contain no real personal information.

### 7.2 Table Columns (Default View)

The full record has 26 fields, which is too wide for one table. The default table shows the most useful columns; the remaining fields are available in the optional row detail view (FR-19).

| # | Column header | Source field |
|---|---|---|
| 1 | First Name | `personal_details.first_name` |
| 2 | Last Name | `personal_details.last_name` |
| 3 | Date of Birth | `personal_details.date_of_birth` |
| 4 | Gender | `personal_details.gender` |
| 5 | Nationality | `personal_details.nationality` |
| 6 | Email | `contact_information.email` |
| 7 | Phone | `contact_information.phone` |
| 8 | City | `contact_information.city` |
| 9 | Country | `contact_information.country` |
| 10 | Job Title | `current_position.job_title` |
| 11 | Department | `current_position.department` |
| 12 | Employer | `current_position.employer_organization` |
| 13 | Start Date | `current_position.start_date` |
| 14 | Highest Degree | `education.highest_degree` |
| 15 | Field of Study | `education.field_of_study` |
| 16 | Skills / Experience | `skills_experience` |

> **Open question:** Should the table show *all* 26 fields instead (with horizontal scroll)? The default above is a proposal. See Section 12.

### 7.3 Data Loading

- For v0.1, the JSON file is bundled with the app (loaded from a static file or imported at build time).
- Data is read-only.
- Display values as-is (no transformation), except dates may optionally be formatted consistently.

## 8. UI / UX Requirements

- **Login page:** centered card with title, two inputs, a primary button, and an inline error area.
- **Dashboard:** top bar (title + Logout), then the table below it.
- **Table:** sticky header, zebra or hover row highlight, horizontal scroll on narrow screens so the page itself does not scroll sideways.
- **Responsive:** usable on desktop (primary) and tablet/mobile (table scrolls horizontally).
- **Accessibility:** form labels linked to inputs, keyboard navigable, sufficient color contrast, visible focus states, semantic `<table>` markup.
- **Feedback:** disable the Login button or show a loading state while submitting.

## 9. Security Considerations

The hardcoded `admin` / `admin123` credentials are **for development and demo only**.

| Risk | v0.1 handling | Later improvement |
|---|---|---|
| Hardcoded credentials | Acceptable for prototype only. Do not deploy publicly with them. | Store users in a database with hashed passwords (bcrypt/argon2). |
| Credentials checked in the browser | If auth is client-only, it is **not real security**: anyone can read the credentials in the page source. | Validate on a server and issue a session cookie (`HttpOnly`, `Secure`, `SameSite`) or a signed token. |
| Protected data exposed | If the JSON is bundled into the front end, it is downloadable without logging in. Fine for synthetic data, not for real data. | Serve profile data from an authenticated API endpoint. |
| Brute-force login | Not handled. | Rate limiting / lockout. |
| Transport security | Use HTTPS in any deployed environment. | Enforce HTTPS and security headers. |

Because the data is synthetic, these trade-offs are acceptable for v0.1, but this must be revisited before using any real data.

## 10. Technical Notes (Suggested, Not Mandatory)

| Area | Suggestion |
|---|---|
| Front end | React (Vite) or plain HTML/CSS/JS |
| Routing | `/login`, `/dashboard`, and a redirect from `/` to `/login` or `/dashboard` based on auth state |
| Auth (v0.1) | Simple check against the hardcoded credentials; store a flag in `sessionStorage` or a cookie |
| Auth (preferred) | A small backend endpoint `POST /api/login` that checks credentials and sets a session cookie |
| Table | Plain `<table>` or a library such as TanStack Table for sorting/filtering/pagination |
| Data | Import `synthetic_profiles.json` directly, or fetch it from `/api/profiles` |
| Config | Keep credentials in environment variables or a config file, not scattered through the code, so they are easy to replace later |

## 11. Acceptance Criteria

1. **Login success:** Entering `admin` / `admin123` on `/login` redirects to `/dashboard`.
2. **Login failure:** Any other username/password combination shows an error and stays on `/login`.
3. **Empty fields:** Submitting with an empty username or password shows a validation message.
4. **Route protection:** Opening `/dashboard` while logged out redirects to `/login`.
5. **Table content:** The dashboard table shows exactly 25 rows matching the records in `synthetic_profiles.json`, with values correctly mapped to the columns in Section 7.2.
6. **Logout:** Clicking Logout returns to `/login`, and pressing the browser Back button does not show the dashboard again without logging in.
7. **Error/empty state:** If the data cannot be loaded or is empty, the dashboard shows a clear message instead of a broken table.
8. **Responsiveness:** On a narrow screen, the table scrolls horizontally and the layout does not break.

## 12. Open Questions

1. Should the table display all fields or only the proposed 16 columns?
2. Is search, sort, and pagination required for v0.1, or only a plain table?
3. Should authentication be client-side only (prototype) or validated by a backend?
4. What framework, hosting, and deployment target should be used?
5. Will the data source later change to a database or API? If so, what is the expected data volume?

## 13. Future Enhancements (Backlog)

- Real user management (multiple users, roles, password hashing).
- CRUD operations on profiles (add, edit, delete).
- Import/upload a JSON or CSV file from the UI.
- Export the table to CSV/Excel.
- Charts and summary cards on the dashboard (e.g. profiles by department, gender, or country).
- Advanced filters (department, degree, country).
- Audit logging of logins.

## 14. Milestones (Suggested)

| Milestone | Scope |
|---|---|
| M1 | Project setup, routing, and login page UI |
| M2 | Authentication logic, protected route, logout |
| M3 | Dashboard table with data from JSON |
| M4 | Search, sort, pagination, and responsive polish |
| M5 | Testing against acceptance criteria and deployment |
