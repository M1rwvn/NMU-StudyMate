# NMU StudyMate

Prototype of a study portal for university students: login, a dashboard with enrolled-course count and upcoming assignments, a course list, a weekly schedule, a profile page and a study chatbot.

**Status: unfinished prototype. It does not run as committed.** Known gaps, so nobody loses time on them:

- The Flask app (`app.py`) looks for its pages in a `templates/` folder, but the HTML files sit in the repository root, so the first request fails with `TemplateNotFound`.
- `study_mate.db` is committed with no tables. `init_db.py` builds the schema and seed data, but it hashes passwords with SHA-256 while `app.py` checks them with Werkzeug, so seeded accounts cannot log in.
- `app.secret_key` is a placeholder and must be replaced before any real use.
- The chatbot (`chatbot.js`) answers from sample data written in the script, not from the database.
- There is no `requirements.txt`. The code needs `flask`.

## What the code contains

| File | What it does |
|---|---|
| `app.py` | Flask routes: login, logout, dashboard, courses, schedule, profile |
| `init_db.py` | SQLite schema (users, courses, enrollments, assignments) and seed data |
| `*.html`, `*.css`, `*.js` | Login, dashboard, courses, schedule, profile, chat and chatbot pages |
| `settings.json` | Live Server port for local front-end work |

Features from an earlier version of this README that are not in the code, and are therefore not claimed: course discussions, deadline notifications, lecture file uploads, admin reports. There is no demo video.

## Next steps

1. Move the HTML files into `templates/` and the CSS and JS into `static/`.
2. Use one password-hashing method in `init_db.py` and `app.py`.
3. Replace the secret key and add `requirements.txt`.

## Screenshots

Rendered from the repo's own HTML pages. The dashboard, courses and schedule pages ship with hardcoded demo content (sample student "Malak", sample courses and dates), which is what the screenshots show.

The NMU-branded sign-in page:

![Sign-in page](docs/screenshots/login.png)

Dashboard overview with course, assignment, class and GPA cards:

![Dashboard](docs/screenshots/dashboard.png)

Course list with progress bars:

![Courses page](docs/screenshots/courses.png)

Weekly schedule table:

![Schedule page](docs/screenshots/schedule.png)

AI study assistant chat page:

![AI assistant](docs/screenshots/ai-assistant.png)
