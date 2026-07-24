"""Web-based Student Management System."""
import csv
import os
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")
FIELDS = ["Roll No", "Name", "Age", "Class", "Marks"]


def read_students():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_students(students):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


STYLE = """
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f7fb;color:#182033;font:15px system-ui,sans-serif}.layout{display:flex;min-height:100vh}aside{width:235px;background:#fff;border-right:1px solid #e7e9f0;padding:30px 18px}.logo{font-size:23px;font-weight:800;padding:0 14px 38px}.logo span{color:#4f46e5}nav a{display:block;color:#7a8498;text-decoration:none;font-weight:650;padding:13px 14px;border-radius:11px;margin:5px 0}nav a.active,nav a:hover{background:#eef0ff;color:#4f46e5}nav i{display:inline-block;width:25px;font-style:normal}main{width:100%;max-width:1450px;padding:38px clamp(22px,5vw,70px)}header{display:flex;justify-content:space-between;align-items:center;margin-bottom:32px}h1{margin:0;font-size:30px;letter-spacing:-1px}.sub{color:#778196;margin:6px 0}.avatar{background:linear-gradient(135deg,#6366f1,#8b5cf6);color:#fff;border-radius:50%;display:grid;place-items:center;width:42px;height:42px;font-weight:700}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-bottom:26px}.card,.panel{background:#fff;border:1px solid #e7e9f0;border-radius:16px;padding:22px;box-shadow:0 6px 18px #17203308}.label{font-size:12px;color:#798398;font-weight:700}.value{font-size:29px;font-weight:800;margin-top:9px}.icon{float:right;background:#f1f2ff;padding:9px;border-radius:10px}.toolbar{display:flex;justify-content:space-between;align-items:center;gap:15px;margin-bottom:18px}h2{font-size:18px;margin:0}.search{display:flex;gap:8px}input{border:1px solid #dfe3ed;border-radius:9px;padding:11px 13px;font:inherit;outline:0}input:focus{border-color:#4f46e5}button,.button{border:0;background:#4f46e5;color:#fff;border-radius:9px;padding:11px 15px;font:inherit;font-weight:700;cursor:pointer;text-decoration:none;display:inline-block}.secondary{background:#eef0ff;color:#4f46e5}.danger{background:#fff0f0;color:#dc2626;padding:8px 10px}table{width:100%;border-collapse:collapse}th{font-size:12px;color:#8992a4;text-align:left;padding:12px 9px;border-bottom:1px solid #e7e9f0;text-transform:uppercase}td{padding:14px 9px;border-bottom:1px solid #f0f1f5}.person{font-weight:700;display:flex;align-items:center;gap:9px}.mini{display:grid;place-items:center;background:#e9e7ff;color:#4f46e5;border-radius:8px;width:32px;height:32px;font-size:12px}.empty{text-align:center;color:#798398;padding:45px}.form{max-width:650px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:17px;margin:22px 0}label{font-size:13px;font-weight:700;color:#4b5563}label input{display:block;width:100%;margin-top:7px}.full{grid-column:1/-1}.error{background:#fff1f2;color:#be123c;padding:12px;border-radius:9px;margin-bottom:15px}@media(max-width:780px){aside{width:70px;padding:22px 9px}.logo{font-size:0;padding:0 8px 35px}.logo span{font-size:22px}nav a{font-size:0;text-align:center}nav i{font-size:18px;width:auto}main{padding:25px 15px}.cards{grid-template-columns:1fr}.toolbar{align-items:stretch;flex-direction:column}.search{width:100%}.search input{flex:1}.panel{overflow:auto}table{min-width:650px}}
</style>"""

DASHBOARD = """<!doctype html><html><head><meta name=viewport content='width=device-width,initial-scale=1'><title>{{ title }}</title>""" + STYLE + """</head><body><div class=layout><aside><div class=logo>Student<span>Hub</span></div><nav><a class=active href=/><i>▦</i>Dashboard</a><a href=/students><i>◉</i>All Student Information</a><a href=#settings><i>⚙</i>Settings</a></nav></aside><main><header><div><h1>All Student Information</h1><p class=sub>View and manage every student record.</p></div><div class=avatar>SH</div></header><section class=cards><div class=card><span class=icon>👥</span><div class=label>TOTAL STUDENTS</div><div class=value>{{ total }}</div></div><div class=card><span class=icon>📈</span><div class=label>AVERAGE MARKS</div><div class=value>{{ average }} <small class=sub>/ 100</small></div></div><div class=card><span class=icon>🏆</span><div class=label>TOP MARKS</div><div class=value>{{ top }} <small class=sub>/ 100</small></div></div></section><section class='panel' id=students><div class=toolbar><h2>All Students</h2><form class=search><input name=q value='{{ query }}' placeholder='Search by name or roll no'><button>Search</button><a class='button secondary' href=/add>＋ Add Student</a></form></div>{% if students %}<table><tr><th>Student</th><th>Roll No</th><th>Age</th><th>Class</th><th>Marks</th><th>Actions</th></tr>{% for s in students %}<tr><td><div class=person><span class=mini>{{ s['Name'][:2].upper() }}</span>{{ s['Name'] }}</div></td><td>{{ s['Roll No'] }}</td><td>{{ s['Age'] }}</td><td>{{ s['Class'] }}</td><td><b>{{ s['Marks'] }}</b></td><td><a class='button secondary' href='/edit/{{ s['Roll No'] }}'>Edit</a> <form style='display:inline' method=post action='/delete/{{ s['Roll No'] }}'><button class=danger onclick="return confirm('Delete this student?')">Delete</button></form></td></tr>{% endfor %}</table>{% else %}<div class=empty>No student records found. Add your first student to get started.</div>{% endif %}</section></main></div></body></html>"""

FORM = """<!doctype html><html><head><meta name=viewport content='width=device-width,initial-scale=1'><title>{{ title }}</title>""" + STYLE + """</head><body><div class=layout><aside><div class=logo>Student<span>Hub</span></div><nav><a class=active href=/><i>▦</i>Dashboard</a><a href=/students><i>◉</i>All Student Information</a></nav></aside><main><header><div><h1>{{ title }}</h1><p class=sub>Keep your student information up to date.</p></div><div class=avatar>SH</div></header><section class='panel form'>{% if error %}<div class=error>{{ error }}</div>{% endif %}<form method=post><div class=grid><label>Roll Number<input name='Roll No' value="{{ student.get('Roll No','') }}" {% if editing %}readonly{% endif %} required></label><label>Name<input name=Name value="{{ student.get('Name','') }}" required></label><label>Age<input name=Age type=number min=1 value="{{ student.get('Age','') }}" required></label><label>Class<input name=Class value="{{ student.get('Class') }}" required></label><label class=full>Marks<input name=Marks type=number min=0 max=100 step=.1 value="{{ student.get('Marks','') }}" required></label></div><button>{{ 'Save Changes' if editing else 'Add Student' }}</button> <a class='button secondary' href=/>Cancel</a></form></section></main></div></body></html>"""

FORM = FORM.replace(
    "</form></section></main>",
    """</form></section><section class='panel' style='margin-top:26px'><div class=toolbar><h2>All Student Information</h2><span class=sub>{{ students|length }} students</span></div>{% if students %}<table><tr><th>Student</th><th>Roll No</th><th>Age</th><th>Class</th><th>Marks</th><th>Actions</th></tr>{% for s in students %}<tr><td><div class=person><span class=mini>{{ s['Name'][:2].upper() }}</span>{{ s['Name'] }}</div></td><td>{{ s['Roll No'] }}</td><td>{{ s['Age'] }}</td><td>{{ s['Class'] }}</td><td><b>{{ s['Marks'] }}</b></td><td><a class='button secondary' href='/edit/{{ s['Roll No'] }}'>Edit</a> <form style='display:inline' method=post action='/delete/{{ s['Roll No'] }}'><button class=danger onclick=\"return confirm('Delete this student?')\">Delete</button></form></td></tr>{% endfor %}</table>{% else %}<div class=empty>No student records found yet.</div>{% endif %}</section></main>""",
)


def render_form(student, title, error="", editing=False):
    students = read_students()
    students.sort(key=lambda item: item["Name"].strip().casefold())
    return render_template_string(FORM, title=title, student=student, error=error, editing=editing, students=students)


def marks_stats(students):
    values = []
    for student in students:
        try:
            values.append(float(student["Marks"]))
        except (KeyError, ValueError):
            continue
    return (f"{sum(values) / len(values):.1f}" if values else "0.0", f"{max(values):.1f}" if values else "0.0")


@app.route("/")
def dashboard():
    return redirect(url_for("add_student"))


@app.route("/students")
def all_students():
    query = request.args.get("q", "").strip().lower()
    students = read_students()
    students = [student for student in students if query in student["Name"].lower() or query in student["Roll No"].lower()]
    students.sort(key=lambda student: student["Name"].strip().casefold())
    all_records = read_students()
    average, top = marks_stats(all_records)
    return render_template_string(
        DASHBOARD,
        title="StudentHub",
        students=students,
        total=len(students),
        average=average,
        top=top,
        query=query,
    )


@app.route("/add", methods=["GET", "POST"])
def add_student():
    student = {field: request.form.get(field, "").strip() for field in FIELDS}
    if request.method == "POST":
        students = read_students()
        if not all(student.values()):
            return render_form(student, "Add Student", "Please fill in every field.")
        if any(s["Roll No"] == student["Roll No"] for s in students):
            return render_form(student, "Add Student", "That roll number already exists.")
        students.append(student)
        save_students(students)
        return redirect(url_for("dashboard"))
    return render_form(student, "Add Student")


@app.route("/edit/<roll_no>", methods=["GET", "POST"])
def edit_student(roll_no):
    students = read_students()
    student = next((s for s in students if s["Roll No"] == roll_no), None)
    if student is None:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        for field in FIELDS[1:]:
            student[field] = request.form.get(field, "").strip()
        save_students(students)
        return redirect(url_for("dashboard"))
    return render_form(student, "Edit Student", editing=True)


@app.post("/delete/<roll_no>")
def delete_student(roll_no):
    save_students([s for s in read_students() if s["Roll No"] != roll_no])
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
