
# MiniRecruit — Simple Recruitment System with Flask and Supabase

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-green)
![Status](https://img.shields.io/badge/Status-Workshop%20Prototype-orange)

**MiniRecruit** is a simple recruitment web application built with Python Flask and Supabase.

This project demonstrates how to build a basic recruitment workflow, from displaying job vacancies and collecting candidate applications to storing recruitment data in a relational PostgreSQL database.

It is designed as practical workshop material for learning web application development, database integration, and Supabase.

---

## 1. Project Overview

MiniRecruit simulates a basic recruitment platform for a banking institution.

The application allows candidates to:

- Browse available job vacancies.
- View job descriptions and requirements.
- Submit job applications.
- Receive an application reference.

Administrators can:

- View available vacancies.
- Review submitted applications.
- View candidate information.
- See the position applied for.
- Monitor application status.

### Application Illustration

**Recruitment website**

![MiniRecruit Screenshot 1](minirecruit1.png)

**Recruitment application and dashboard**

![MiniRecruit Screenshot 2](minirecruit2.png)

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| HTML | Web page structure |
| Bootstrap | Frontend styling |
| CSS | Custom styling |
| Jinja2 | Dynamic HTML templates |
| Supabase | Backend-as-a-Service |
| PostgreSQL | Relational database |
| Supabase Python SDK | Database integration |
| python-dotenv | Environment configuration |
| GitHub | Source code repository |
| GitHub Codespaces | Cloud development environment |

### Application Architecture

The application follows a simple three-layer architecture.

```text
+-----------------------------+
|       Web Browser           |
|                             |
|  Candidate / Administrator  |
+--------------+--------------+
               |
               | HTTP Request
               v
+-----------------------------+
|       Flask Application     |
|                             |
|  Python Backend             |
|  Jinja2 Templates           |
|  Supabase Python SDK        |
+--------------+--------------+
               |
               | Supabase API
               v
+-----------------------------+
|       Supabase              |
|                             |
|       PostgreSQL            |
|                             |
|  +-----------------------+  |
|  | jobs                  |  |
|  +-----------------------+  |
|                             |
|  +-----------------------+  |
|  | applicants            |  |
|  +-----------------------+  |
|                             |
|  +-----------------------+  |
|  | applications          |  |
|  +-----------------------+  |
+-----------------------------+
```

The browser communicates with Flask. Flask communicates with Supabase using server-side credentials.

The Supabase secret key is never exposed to the browser.

---

## 3. Repository Structure

```text
minirecruit/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── minirecruit1.png
├── minirecruit2.png
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── jobs.html
│   ├── job_detail.html
│   ├── application.html
│   └── admin.html
│
└── static/
    └── css/
        └── style.css
```

The `.env` file is created locally in GitHub Codespaces and must never be committed to GitHub.

---

# PART 1 — BUILDING THE APPLICATION

## 4. Step 1: Create a GitHub Repository

Create a new GitHub repository named:

```text
minirecruit
```

Repository:

https://github.com/priandoyo/minirecruit

The repository stores the source code and workshop documentation.

## 5. Step 2: Open GitHub Codespaces

Open the repository.

1. Click **Code**.
2. Select **Codespaces**.
3. Create a new Codespace.
4. Wait for the VS Code environment to load.

GitHub Codespaces provides a cloud-based development environment.

No local Python installation is required.

Open the integrated terminal.

Move to the project directory:

```bash
cd /workspaces/minirecruit
```

## 6. Step 3: Install Python Dependencies

Create or update `requirements.txt`:

```text
Flask
gunicorn
supabase
python-dotenv
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Explanation:

| Package | Purpose |
|---|---|
| Flask | Web application framework |
| gunicorn | Production WSGI server |
| supabase | Supabase Python client |
| python-dotenv | Loads environment variables |

The application initially started with Flask only.

Supabase and python-dotenv were added when the project moved from in-memory storage to a persistent database.

## 7. Step 4: Build the Initial Flask Application

The initial version used Python lists to store vacancies and applications.

For example:

```python
jobs = [
    {
        "id": 1,
        "title": "IT Risk Management Officer"
    }
]

applications = []
```

This approach is useful for understanding Flask routes and templates.

However, there is an important limitation:

**In-memory data disappears when the Flask process restarts.**

This is why we introduced Supabase.

The objective was to replace temporary Python storage with persistent PostgreSQL storage.

---

# PART 2 — SUPABASE DATABASE

## 8. Step 5: Create a Supabase Project

Open:

https://supabase.com/

1. Sign in or create an account.
2. Create a new project.
3. Enter the project name:

```text
MiniRecruit
```

4. Set a strong database password.
5. Select a suitable region.
6. Wait for the project to finish provisioning.

For this workshop, the project was created in the Tokyo region.

A different region can also be used.

Supabase provides a managed PostgreSQL database and an API that can be accessed through its client libraries.

## 9. Step 6: Obtain Supabase Configuration

Open your Supabase project settings and find:

- Project URL
- Server-side secret key

The application requires these values to connect to Supabase.

**Security warning:**

Never put your Supabase secret key directly inside:

- `app.py`
- HTML templates
- JavaScript
- README.md
- Public GitHub repositories

Use environment variables instead.

Supabase secret/service-role credentials have privileged database access. They must only be used by trusted server-side applications.

Do not confuse a secret key with a publishable/anon key. The code in this workshop uses a privileged server-side credential.

## 10. Step 7: Configure .gitignore

The repository should contain a `.gitignore` file.

Example:

```gitignore
__pycache__/
.venv/
.env
*.pyc
```

The most important line is:

```text
.env
```

This prevents Git from tracking the local environment file.

## 11. Step 8: Create the .env File

In GitHub Codespaces, open the terminal:

```bash
touch .env
```

Open `.env` and enter your own configuration:

```dotenv
SUPABASE_URL=https://YOUR_PROJECT_REF.supabase.co
SUPABASE_KEY=YOUR_SUPABASE_SECRET_KEY
FLASK_SECRET_KEY=YOUR_RANDOM_SECRET_VALUE
```

Replace the example values with your own credentials.

Do not copy real credentials into this README.

### Verify that .env is ignored

Run:

```bash
git check-ignore -v .env
```

Git should identify `.env` as an ignored file.

You can also check:

```bash
git status --short
```

The `.env` file should not appear as an untracked file.

**Important:** `.gitignore` does not automatically remove a file that was already committed. If a credential was previously exposed, rotate it in Supabase.

---

## 12. Step 9: Create the Database Tables

Open Supabase.

Navigate to:

**SQL Editor → New Query**

Execute the following SQL.

### Table 1: Jobs

```sql
CREATE TABLE public.jobs (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    title TEXT NOT NULL,
    department TEXT,
    location TEXT,
    type TEXT DEFAULT 'Full-time',
    description TEXT,
    requirements TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

This table stores job vacancies.

### Table 2: Applicants

```sql
CREATE TABLE public.applicants (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

This table stores candidate information.

### Table 3: Applications

```sql
CREATE TABLE public.applications (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    job_id BIGINT REFERENCES public.jobs(id),
    applicant_id BIGINT REFERENCES public.applicants(id),
    status TEXT DEFAULT 'Submitted',
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

This table stores the relationship between candidates and job vacancies.

### Database Relationship

```text
          jobs
           |
           | id
           |
           v
      applications
           ^
           |
           | applicant_id
           |
       applicants
```

More specifically:

- One job can have multiple applications.
- One applicant can submit multiple applications.
- Each application references one job and one applicant.

This is a simple relational database design.

## 13. Step 10: Insert Sample Vacancies

Execute the following SQL:

```sql
INSERT INTO public.jobs
(title, department, location, type, description, requirements)
VALUES

(
    'IT Risk Management Officer',
    'Information Technology',
    'Jakarta',
    'Full-time',
    'Support IT risk management and IT governance.',
    'Bachelor degree in IT or related fields.'
),

(
    'Data Analyst',
    'Digital Banking',
    'Jakarta',
    'Full-time',
    'Analyze banking data and develop business intelligence reports.',
    'Bachelor degree in Statistics or Computer Science.'
),

(
    'Cybersecurity Specialist',
    'Information Security',
    'Jakarta',
    'Full-time',
    'Monitor cybersecurity risks and support security operations.',
    'Experience in cybersecurity.'
);
```

After execution, verify the records using Supabase Table Editor.

Expected initial data:

| Table | Records |
|---|---:|
| jobs | 3 |
| applicants | 0 |
| applications | 0 |

## 14. Step 11: Enable Row Level Security

Execute:

```sql
ALTER TABLE public.jobs ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.applicants ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.applications ENABLE ROW LEVEL SECURITY;
```

RLS stands for Row Level Security.

It controls which database rows can be accessed through policies.

For this workshop, the Flask application uses a privileged server-side Supabase credential.

The credential must remain on the server and must never be exposed to the frontend.

### Grant database privileges

During development, the first Supabase connection attempt returned a database permission error.

The following SQL resolved the missing table privileges for the trusted backend role:

```sql
GRANT USAGE ON SCHEMA public TO service_role;

GRANT ALL PRIVILEGES ON TABLE
    public.jobs,
    public.applicants,
    public.applications
TO service_role;
```

This grant is for the privileged backend role, not anonymous browser users.

Do not disable RLS simply to make the application work.

For a production application, implement authentication, least-privilege permissions, and carefully designed RLS policies.

---

# PART 3 — CONNECT FLASK TO SUPABASE

## 15. Step 12: Configure the Supabase Python Client

The Flask application loads the environment variables:

```python
import os

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)
```

This connects Flask to Supabase.

The credentials are retrieved from `.env`, rather than hardcoded in the source code.

## 16. Step 13: Retrieve Job Vacancies

Instead of reading vacancies from a Python list, Flask retrieves them from PostgreSQL.

Example:

```python
result = (
    supabase
    .table("jobs")
    .select("*")
    .order("id")
    .execute()
)

jobs = result.data
```

This query retrieves job records from Supabase.

The returned data is then passed to the Jinja template.

## 17. Step 14: Submit a Candidate Application

When a candidate submits the form, Flask receives:

- Name
- Email
- Phone number
- Selected job ID

The application first inserts the candidate:

```python
applicant_result = (
    supabase
    .table("applicants")
    .insert({
        "name": name,
        "email": email,
        "phone": phone
    })
    .execute()
)

applicant = applicant_result.data[0]
```

Then it inserts the application:

```python
application_result = (
    supabase
    .table("applications")
    .insert({
        "job_id": job_id,
        "applicant_id": applicant["id"],
        "status": "Submitted"
    })
    .execute()
)
```

Notice the relationship:

```text
Applicant ID
     |
     v
applications.applicant_id

Job ID
     |
     v
applications.job_id
```

The application record connects the candidate and the vacancy.

## 18. Step 15: Update the Admin Dashboard

The original dashboard used simple Python dictionaries.

For example:

```python
item.name
item.email
item.job_id
```

After moving to Supabase, the dashboard retrieves related records from multiple tables.

The query uses:

```python
applications_result = (
    supabase
    .table("applications")
    .select(
        "id, status, created_at, "
        "applicants(name, email, phone), "
        "jobs(title)"
    )
    .order("created_at", desc=True)
    .execute()
)

applications = applications_result.data
```

The updated dashboard therefore accesses:

```text
item.id
item.applicants.name
item.applicants.email
item.applicants.phone
item.jobs.title
item.status
item.created_at
```

This demonstrates how related PostgreSQL records can be retrieved through Supabase.

---

# PART 4 — RUN AND TEST THE APPLICATION

## 19. Step 16: Run Flask

In the Codespaces terminal:

```bash
python app.py
```

The application listens on port:

```text
5000
```

GitHub Codespaces should offer to open the forwarded port.

If not:

1. Open the Ports tab.
2. Find port 5000.
3. Open the forwarded application URL.

Keep the Flask process running.

## 20. Step 17: Test the Database Connection

The application includes a temporary diagnostic route:

```text
/test-db
```

Open the route in your browser:

```text
https://YOUR-CODESPACE-5000.app.github.dev/test-db
```

Expected response:

```json
{
    "connection": "success",
    "database": "Supabase PostgreSQL",
    "total_jobs": 3,
    "jobs": [
        {
            "id": 1,
            "title": "IT Risk Management Officer"
        },
        {
            "id": 2,
            "title": "Data Analyst"
        },
        {
            "id": 3,
            "title": "Cybersecurity Specialist"
        }
    ]
}
```

This confirms that Flask can retrieve data from Supabase.

**Important:** `/test-db` is a browser route, not a terminal command.

Typing this into Bash:

```bash
/test-db
```

will produce:

```text
bash: /test-db: No such file or directory
```

The route must be opened through the browser.

## 21. Step 18: Test the Recruitment Workflow

Open the MiniRecruit homepage.

The application should display three vacancies.

Test the following journey:

1. Open the homepage.
2. Select IT Risk Management Officer.
3. View the job details.
4. Click Apply Now.
5. Enter fictional candidate information.
6. Submit the application.

Example test data:

| Field | Value |
|---|---|
| Name | Test Candidate |
| Email | test@example.com |
| Phone | 08123456789 |

Do not use real candidate information in this workshop.

## 22. Step 19: Verify Supabase Records

Open Supabase Table Editor.

Check the following tables:

| Table | Expected records after one submission |
|---|---:|
| jobs | 3 |
| applicants | 1 |
| applications | 1 |

If the submission is successful, you should see:

- A new applicant record.
- A new application record.
- The correct job ID.
- The correct applicant ID.
- Application status set to Submitted.

This confirms that the application is using persistent database storage.

## 23. Step 20: Test the Admin Dashboard

Open:

```text
https://YOUR-CODESPACE-5000.app.github.dev/admin
```

The dashboard should display:

- Total vacancies.
- Total applications.
- Candidate name.
- Email address.
- Phone number.
- Applied position.
- Application status.
- Submission date.

The dashboard reads data from Supabase rather than an in-memory Python list.

---

# PART 5 — ERRORS AND LESSONS LEARNED

## 24. Mistakes Encountered During Development

This section documents the actual problems encountered while building MiniRecruit.

### Problem 1: Application Data Was Stored in Memory

**Initial implementation:**

```python
applications = []
```

**Problem:**

Data disappeared when Flask restarted.

**Solution:**

Move application records to Supabase PostgreSQL.

**Learning point:**

In-memory storage is useful for simple demonstrations, but persistent applications require a database.

### Problem 2: GitHub and Codespaces Are Not Automatically Synchronized

**Problem:**

Changes made inside Codespaces do not automatically become commits in GitHub.

**Solution:**

Use Git to commit and push:

```bash
git add .
git commit -m "Update MiniRecruit"
git push
```

**Learning point:**

Codespaces is a development environment connected to GitHub, not an automatic publishing mechanism.

### Problem 3: Accidental Exposure of a Supabase Secret Key

**Problem:**

During credential configuration, GitHub secret scanning warned about a Supabase secret key.

The key was at risk of being included in a GitHub commit.

**Solution:**

- Do not allow or commit exposed credentials.
- Keep credentials in `.env`.
- Ensure `.env` is included in `.gitignore`.
- Rotate the Supabase key if it was exposed.

**Learning point:**

A public GitHub repository must never contain privileged database credentials.

### Problem 4: .env Was Not Visible in the GitHub Repository

**Problem:**

The `.env` file was created in Codespaces but was not visible in GitHub.

**Explanation:**

This was expected because `.env` was included in `.gitignore`.

**Learning point:**

Local environment configuration should be separated from application source code.

### Problem 5: Supabase Permission Denied

**Error:**

```text
postgrest.exceptions.APIError

permission denied for table jobs

code: 42501
```

**Explanation:**

The database role did not have the required table privileges.

**Solution:**

Execute the SQL grant statements in Supabase SQL Editor.

```sql
GRANT USAGE ON SCHEMA public TO service_role;

GRANT ALL PRIVILEGES ON TABLE
    public.jobs,
    public.applicants,
    public.applications
TO service_role;
```

**Learning point:**

Database connectivity and database authorization are different things.

A successful connection does not automatically mean the database role has permission to access every table.

### Problem 6: Executing a Flask Route in the Terminal

**Incorrect command:**

```bash
/test-db
```

**Error:**

```text
bash: /test-db: No such file or directory
```

**Explanation:**

The terminal interprets `/test-db` as a filesystem path.

**Solution:**

Open the route in the browser using the forwarded Codespaces URL.

**Learning point:**

A Flask route is an HTTP endpoint, not a shell command.

### Problem 7: Admin Dashboard Used the Old Data Structure

**Original template:**

```jinja2
{{ item.name }}
{{ item.email }}
{{ item.job_id }}
```

**Problem:**

The Supabase query returned related applicant and job objects.

**Solution:**

Update the template:

```jinja2
{{ item.applicants.name }}
{{ item.applicants.email }}
{{ item.applicants.phone }}
{{ item.jobs.title }}
```

**Learning point:**

When the database model changes, the backend query and frontend template must also be updated.

### Problem 8: Database Connection Test

After resolving the permission issue, the `/test-db` endpoint returned:

```json
{
    "connection": "success",
    "database": "Supabase PostgreSQL",
    "total_jobs": 3
}
```

**Learning point:**

Always test the database connection before troubleshooting the entire application.

---

# PART 6 — SECURITY CONSIDERATIONS

## 25. Security Checklist

MiniRecruit is an educational prototype.

It is not designed for real recruitment operations.

### API Keys and Credentials

- [ ] No Supabase secret key in `app.py`.
- [ ] No Supabase secret key in HTML or JavaScript.
- [ ] No API keys in README.md.
- [ ] `.env` is included in `.gitignore`.
- [ ] Supabase credentials are stored as environment variables.
- [ ] Exposed credentials have been rotated.
- [ ] Each participant uses their own Supabase project and credentials.

### Database Security

- [ ] Row Level Security is enabled.
- [ ] Privileged database credentials are used only server-side.
- [ ] No anonymous access to sensitive applicant records.
- [ ] Database privileges are granted deliberately.
- [ ] Real candidate information is not used in the workshop.

### Application Security

- [ ] The admin route is not publicly exposed as a real administration interface.
- [ ] The diagnostic `/test-db` route is removed or protected before public deployment.
- [ ] A strong Flask secret key is configured.
- [ ] Input validation is implemented.
- [ ] Errors do not reveal database credentials or sensitive information.

### Production Limitations

The workshop implementation does not yet include:

- Administrator authentication.
- Role-based access control.
- CSRF protection.
- Rate limiting.
- Production-grade input validation.
- Audit logging.
- Privacy and data retention controls.
- Secure CV upload.
- Database transaction handling for the two separate application inserts.

The applicant and application inserts are separate database operations. If the second operation fails, an applicant record may remain without an application record.

A production system should use a database transaction or a carefully designed PostgreSQL function/RPC.

**Do not use this prototype to collect real candidate information.**

---

# PART 7 — GITHUB WORKFLOW

## 26. Commit and Push the Completed Application

After testing, check the changes:

```bash
git status
```

Make sure `.env` is not included.

Stage the project files:

```bash
git add app.py requirements.txt templates/admin.html README.md .gitignore
```

Review the staged changes:

```bash
git status
```

Commit:

```bash
git commit -m "Complete MiniRecruit Supabase integration"
```

Push:

```bash
git push
```

After pushing, verify that GitHub contains the latest version of:

- `app.py`
- `requirements.txt`
- `templates/admin.html`
- `README.md`

The `.env` file must remain local and must not be pushed.

---

# PART 8 — WORKSHOP LEARNING OUTCOMES

## 27. What Participants Will Learn

After completing this workshop, participants should understand:

| Area | Learning Outcome |
|---|---|
| Python | Build a simple web application |
| Flask | Create routes and handle form submissions |
| HTML | Build dynamic web pages |
| Bootstrap | Create a responsive interface |
| PostgreSQL | Create relational database tables |
| Supabase | Use a managed PostgreSQL backend |
| Database design | Understand primary and foreign keys |
| API integration | Connect Flask to Supabase |
| Data persistence | Store and retrieve application records |
| Security | Protect API keys and database access |
| GitHub | Manage and publish application source code |

## 28. Suggested Workshop Exercises

After the basic application works, participants can extend the project.

1. Add new job vacancies.
2. Add a job application status update.
3. Implement administrator login.
4. Add candidate search and filtering.
5. Add a recruitment pipeline.
6. Add CV upload using Supabase Storage.
7. Add application statistics and charts.
8. Implement authentication and authorization.
9. Add database transactions.
10. Build a recruitment analytics dashboard.

---

# PART 9 — PROJECT INFORMATION

## 29. Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [priandoyo/minirecruit](https://github.com/priandoyo/minirecruit) |
| Supabase | [supabase.com](https://supabase.com/) |
| GitHub Codespaces | [GitHub Codespaces](https://github.com/features/codespaces) |
| Flask Documentation | [flask.palletsprojects.com](https://flask.palletsprojects.com/) |
| Supabase Python Documentation | [Supabase Python](https://supabase.com/docs/reference/python/introduction) |
| Supabase RLS Documentation | [Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) |

## 30. Final Notes

MiniRecruit demonstrates a simple but meaningful end-to-end application development workflow.

The project started with a basic Flask application using temporary Python lists.

It was then extended with Supabase and PostgreSQL to support persistent recruitment data.

The final workflow demonstrates:

```text
Job Vacancy
     |
     v
Candidate Browsing
     |
     v
Job Application
     |
     v
Flask Backend
     |
     v
Supabase API
     |
     v
PostgreSQL Database
     |
     v
Admin Dashboard
```

The most important lesson is that building a web application is not only about creating a user interface.

It also involves backend processing, database design, data relationships, API integration, configuration management, and security.

**MiniRecruit is a learning project designed to demonstrate these concepts through a practical recruitment use case.**
