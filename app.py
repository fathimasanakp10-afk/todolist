from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")

    if task:
        tasks.append({
            "text": task,
            "done": False
        })

    return redirect(url_for("home"))


@app.route("/done/<int:id>")
def done(id):
    if 0 <= id < len(tasks):
        tasks[id]["done"] = not tasks[id]["done"]

    return redirect(url_for("home"))


@app.route("/delete/<int:id>")
def delete(id):
    if 0 <= id < len(tasks):
        tasks.pop(id)

    return redirect(url_for("home"))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)