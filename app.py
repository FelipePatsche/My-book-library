from flask import Flask, request, render_template, url_for, redirect
import csv
app = Flask(__name__)
@app.route("/")
def index():
    f = []
    with open("books.csv", "r", encoding="utf-8") as a:
        lector = csv.DictReader(a)
        for line in lector:
            f.append(line)
    return render_template("index.html", leitor=f)

@app.get("/add")
def add_book():
    return render_template("add-book.html")

@app.post("/add")
def form():
    numero = 0
    with open("books.csv", "r", encoding="utf-8") as a:
        lector = csv.DictReader(a)
        for line in lector:
            numero += 1
    dicio = {}
    dicio["name"] = request.form.get("book-name")
    dicio["genre"] = request.form.get("book-genre")
    dicio["author"] = request.form.get("book-author")
    dicio["poster"] = request.form.get("poster-url")
    dicio["dat"] = request.form.get("readed-date")
    dicio["rat"] = request.form.get("book-rating")
    dicio["text"] = request.form.get("review-text")
    dicio["id"] = numero
    field = ["name", "genre", "author", "poster", "dat", "rat", "text", "id"]
    with open("books.csv", "a", encoding="utf-8", newline="") as a:
       scriptor = csv.DictWriter(a, fieldnames=field)
       scriptor.writerow(dicio)
    return redirect(url_for("index"))

@app.route("/books/<int:id>")
def details(id):
    with open("books.csv", "r", encoding="utf-8") as a:
        lector = csv.DictReader(a)
        for line in lector:
            if int(line['id']) == id:
                return render_template("book-details.html", leitor=line)
        return render_template("book-details.html", leitor=404), 404
if __name__ == "__main__":
    app.run(debug=True)