# PathFinder

A Flask web application that helps incoming college students at Batangas State
University find degree programmes they qualify for. A student enters their
general weighted average, picks the programmes they are interested in, and the
application reports which ones they meet the grade requirement for.

Built for CPE 404 — Programming Logic and Design.

---

## How it works

The application holds 27 degree programmes, each with a minimum grade
requirement and a short description of what the programme covers. A student
signs up, logs in, and enters their details and average grade. They then tick
the programmes they want evaluated, and each one comes back marked Qualified or
Not Qualified depending on whether their average meets that programme's minimum.

Alongside the evaluation, the application carries a university information
section: vision and mission, core values, announcements, an FAQ, and contact
details.

---

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and create an account to begin.

---

## Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET, POST | Sign up |
| `/login` | GET, POST | Sign in |
| `/home` | GET | Landing page after sign-in |
| `/course_info` | GET | All programmes and their descriptions |
| `/select_courses` | GET, POST | Student details and average grade |
| `/evaluate_courses` | POST | Qualification result per programme |
| `/about` | GET | University vision, mission, core values |
| `/announcements` | GET | University announcements |
| `/administration` | GET | Project team |
| `/faq` | GET | Frequently asked questions |
| `/contact_us` | GET | Contact details |
| `/change_password` | GET, POST | Update password |
| `/logout` | GET | End the session |

---

## Project structure

```
pathfinder/
├── app.py               Routes, programme data, qualification logic
├── requirements.txt
├── static/
│   └── styles.css
└── templates/           15 Jinja2 templates
```

---

## Notes

User accounts are held in a dictionary in memory, so they are cleared when the
server restarts. This was deliberate for the coursework — the focus was on
control flow and modular design rather than persistence. A production version
would use a database and store password hashes rather than plain text.

---

## Built with

Python · Flask · Jinja2 · Bootstrap 4.5 · HTML · CSS · JavaScript
