from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # For now, just print to console (later: save to DB or send email)
        print(f"New message from {name} ({email}): {message}")
        return "Thanks for reaching out!"
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
