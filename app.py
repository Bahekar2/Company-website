from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary data (no database)
employees = [
    {"id": 1, "name": "Shree", "role": "full stack developer", "salary": 300000},
    {"id": 2, "name": "Rohan", "role": "IT", "salary": 120000},
    {"id": 3, "name": "Vicky", "role": "Manager", "salary": 150000},
    {"id": 4, "name": "Sandesh", "role": "MBBS MD", "salary": 200000},
    {"id": 5, "name": "Mayur", "role": "mscit", "salary": 150000},
    
    
    

]

@app.route("/")
def home():
    return redirect("/employees")

@app.route("/employees")
def employees_page():
    return render_template("employees.html", employees=employees)

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_employee(id):
    employee = next((e for e in employees if e["id"] == id), None)

    if employee is None:
        return "Employee not found", 404

    if request.method == "POST":
        employee["name"] = request.form["name"]
        employee["role"] = request.form["role"]
        employee["salary"] = request.form["salary"]
        return redirect(url_for("employees_page"))

    return render_template("edit.html", employee=employee)

@app.route("/delete/<int:id>")
def delete_employee(id):
    global employees
    employees = [e for e in employees if e["id"] != id]
    return redirect(url_for("employees_page"))

if __name__ == "__main__":
    app.run(debug=True)
