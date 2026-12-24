
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def find_synonyms(word):
    conn = sqlite3.connect("synonyms.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT DISTINCT synonym FROM synonyms WHERE word = ?",
        (word,)
    )

    results = cursor.fetchall()
    conn.close()

    return [row[0] for row in results]


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    word = ""

    if request.method == "POST":
        word = request.form.get("word", "").strip().lower()

        synonyms = find_synonyms(word)

        if synonyms:
            result = ", ".join(synonyms)
        else:
            result = "No synonym found"

    return render_template(
        "index.html",
        result=result,
        word=word
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
