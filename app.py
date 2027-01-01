
from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Create database
def create_database():
    conn = sqlite3.connect("students.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            skills TEXT,
            interest TEXT,
            career TEXT
        )
    """)
    conn.commit()
    conn.close()

create_database()

# Career recommendation logic
def recommend_career(skills, interest):
    skills = [s.lower() for s in skills]

    if "python" in skills or "machine learning" in skills:
        career = "AI / Machine Learning Engineer"
        suggestions = ["Machine Learning", "Deep Learning", "Data Science"]

    elif "html" in skills or "css" in skills or "javascript" in skills:
        career = "Web Developer"
        suggestions = ["JavaScript", "React", "Flask"]

    elif "sql" in skills or "excel" in skills:
        career = "Data Analyst"
        suggestions = ["SQL", "Power BI", "Data Visualization"]

    elif "java" in skills or "c" in skills:
        career = "Software Developer"
        suggestions = ["Data Structures", "Algorithms", "OOP"]

    else:
        career = "Software Development Explorer"
        suggestions = ["Python", "HTML", "SQL"]

    if interest == "Artificial Intelligence":
        career = "AI / Machine Learning Engineer"
    elif interest == "Web Development":
        career = "Web Developer"
    elif interest == "Data Science":
        career = "Data Analyst"
    elif interest == "Software Development":
        career = "Software Developer"

    return career, suggestions


# Application interface
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Career Recommendation System</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2ff;
            margin: 0;
            padding: 30px;
        }
        .container {
            max-width: 650px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px #cccccc;
        }
        h1 { color: #4338ca; text-align: center; }
        label { font-weight: bold; display: block; margin-top: 18px; }
        input, select {
            width: 100%;
            padding: 12px;
            margin-top: 8px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 7px;
        }
        .skills {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-top: 12px;
        }
        .skills label {
            font-weight: normal;
            margin: 0;
        }
        .skills input { width: auto; }
        button {
            width: 100%;
            padding: 14px;
            background: #4338ca;
            color: white;
            border: none;
            border-radius: 8px;
            margin-top: 25px;
            font-size: 16px;
            cursor: pointer;
        }
        .result {
            background: #eef2ff;
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
        }
        .result h2 { color: #4338ca; }
    </style>
</head>
<body>
<div class="container">
    <h1>Career Compass</h1>
    <p style="text-align:center">
        Discover your career based on your skills and interests.
    </p>

    <form method="POST">
        <label>Student Name</label>
        <input type="text" name="name" required>

        <label>Email Address</label>
        <input type="email" name="email" required>

        <label>Select Your Technical Skills</label>
        <div class="skills">
            {% for skill in all_skills %}
            <label>
                <input type="checkbox" name="skills" value="{{skill}}">
                {{skill}}
            </label>
            {% endfor %}
        </div>

        <label>Your Career Interest</label>
        <select name="interest" required>
            <option value="">Select your interest</option>
            <option>Artificial Intelligence</option>
            <option>Web Development</option>
            <option>Data Science</option>
            <option>Software Development</option>
        </select>

        <button type="submit">Find My Career</button>
    </form>

    {% if career %}
    <div class="result">
        <h2>Your Career Recommendation</h2>
        <p><b>Student:</b> {{name}}</p>
        <h3>{{career}}</h3>
        <p><b>Skills to develop next:</b></p>
        <ul>
            {% for item in suggestions %}
            <li>{{item}}</li>
            {% endfor %}
        </ul>
        <p>Keep learning and building your skills!</p>
    </div>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    career = None
    suggestions = []
    name = ""

    all_skills = [
        "Python", "Java", "C", "HTML",
        "CSS", "JavaScript", "SQL",
        "Machine Learning", "Excel"
    ]

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        skills = request.form.getlist("skills")
        interest = request.form.get("interest", "")

        career, suggestions = recommend_career(skills, interest)

        conn = sqlite3.connect("students.db")
        conn.execute(
            """INSERT INTO students
            (name, email, skills, interest, career)
            VALUES (?, ?, ?, ?, ?)""",
            (name, email, ", ".join(skills), interest, career)
        )
        conn.commit()
        conn.close()

    return render_template_string(
        HTML,
        all_skills=all_skills,
        career=career,
        suggestions=suggestions,
        name=name
    )

if __name__ == "__main__":
    app.run(debug=False, port=5000)
