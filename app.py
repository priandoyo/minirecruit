from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "minirecruit-development-key"

# Temporary sample vacancies.
# We will replace this with Supabase later.

jobs = [
    {
        "id": 1,
        "title": "IT Risk Management Officer",
        "department": "Information Technology",
        "location": "Jakarta",
        "type": "Full-time",
        "description": "Support IT risk management, IT governance, and operational risk activities.",
        "requirements": "Bachelor degree in IT or related fields. Knowledge of IT risk and governance."
    },
    {
        "id": 2,
        "title": "Data Analyst",
        "department": "Digital Banking",
        "location": "Jakarta",
        "type": "Full-time",
        "description": "Analyze banking data and develop business intelligence reports.",
        "requirements": "Bachelor degree in Statistics, Computer Science, or related fields."
    },
    {
        "id": 3,
        "title": "Cybersecurity Specialist",
        "department": "Information Security",
        "location": "Jakarta",
        "type": "Full-time",
        "description": "Monitor cybersecurity risks and support security operations.",
        "requirements": "Experience in cybersecurity, information security, or IT audit."
    }
]

applications = []


@app.route("/")
def index():
    return render_template("index.html", jobs=jobs)


@app.route("/jobs")
def job_list():
    return render_template("jobs.html", jobs=jobs)


@app.route("/jobs/<int:job_id>")
def job_detail(job_id):
    job = next((j for j in jobs if j["id"] == job_id), None)

    if not job:
        return "Job not found", 404

    return render_template("job_detail.html", job=job)


@app.route("/apply/<int:job_id>", methods=["GET", "POST"])
def apply(job_id):
    job = next((j for j in jobs if j["id"] == job_id), None)

    if not job:
        return "Job not found", 404

    if request.method == "POST":
        application = {
            "id": len(applications) + 1,
            "job_id": job_id,
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone")
        }

        applications.append(application)

        flash(
            f"Thank you! Your application reference is #{application['id']}",
            "success"
        )

        return redirect(url_for("index"))

    return render_template("application.html", job=job)


@app.route("/admin")
def admin():
    return render_template(
        "admin.html",
        applications=applications,
        jobs=jobs
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
