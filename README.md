# Real Estate Office Demo (Streamlit + MySQL)

## Setup

1. Install dependencies:
   - `pip install -r requirements.txt`
2. Create MySQL database and tables using your SQL script (`project_db`).
3. Set DB environment variables (optional, defaults are shown):
   - `DB_HOST` (default: `localhost`)
   - `DB_PORT` (default: `3306`)
   - `DB_USER` (default: `root`)
   - `DB_PASSWORD` (default: empty)
   - `DB_NAME` (default: `project_db`)
4. Run app:
   - `streamlit run app.py`

## App Sections

- `Dashboard`: available properties + top agent metric.
- `Properties`: query-based property views.
- `Sales & Rentals`: top agent, performance, highest sale/rent.
- `About`: contribution log table (for marks) + CSV download.

## Contribution Recording (Marking Requirement)

Open `About` menu in the app and fill the team contribution table before recording/submission.
