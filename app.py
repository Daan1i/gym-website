from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        highlights=[
            "Modern Equipment",
            "Certified Trainers",
            "Flexible Timings",
            "Clean & Safe Environment"
        ]
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/membership")
def membership():
    plans = [
        {"name": "Monthly", "price": "Rs. 3,000"},
        {"name": "Quarterly", "price": "Rs. 8,000"},
        {"name": "Annual", "price": "Rs. 28,000"}
    ]
    return render_template("membership.html", plans=plans)

if __name__ == "__main__":
    app.run(debug=True)
